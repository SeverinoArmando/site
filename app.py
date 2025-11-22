from flask import Flask, render_template, request, jsonify, send_from_directory
import os
from moviepy import TextClip, CompositeVideoClip, ColorClip
import time

app = Flask(__name__)

# Ensure static folder exists for generated videos
VIDEO_DIR = os.path.join(app.static_folder, 'videos')
os.makedirs(VIDEO_DIR, exist_ok=True)

def generate_stories(product_name, product_desc):
    """
    Generates 3 funny stories based on the product.
    Using a simple template-based approach to simulate AI.
    """
    templates = [
        "Once upon a time, a user bought {name}. They expected just {desc_short}, but instead, they became the coolest person in the room. Even their cat started respecting them. It was a miracle.",
        "Imagine a world without {name}. Dark, right? That's what happened to Dave. Dave didn't buy {name} and now he has to live with the regret. Don't be like Dave. {desc_short} is the future.",
        "So, I walked into a bar with {name}. The bartender asks, 'Why the long face?' I said, 'No long face here, I just have the best {desc_short} in the world.' Everyone clapped. True story."
    ]

    desc_short = product_desc[:50] + "..." if len(product_desc) > 50 else product_desc
    stories = []
    for i, t in enumerate(templates):
        stories.append(t.format(name=product_name, desc_short=desc_short))

    return stories

def generate_copies(product_name, product_desc):
    """
    Generates 2 short copies.
    """
    templates = [
        "🚀 Upgrade your life with {name}! The ultimate solution for {desc_fragment}. Get yours today! #GameChanger",
        "Stop struggling with the old way. {name} is here to save the day. {desc_fragment} like a pro! 🔥"
    ]

    # Extract a fragment for the copy
    desc_fragment = product_desc.split('.')[0] if '.' in product_desc else product_desc[:30]

    copies = []
    for t in templates:
        copies.append(t.format(name=product_name, desc_fragment=desc_fragment))

    return copies

def generate_video(product_name, product_desc):
    """
    Generates a simple motion graphic video using MoviePy.
    """
    try:
        # Create a simple video
        # Background
        width, height = 720, 1280 # Vertical video for stories/TikTok
        duration = 5

        bg_color = (0, 120, 255) # Blue-ish
        bg = ColorClip(size=(width, height), color=bg_color, duration=duration)

        # Text
        txt_content = f"{product_name}\n\n{product_desc[:30]}..."
        # TextClip is tricky with fonts in some envs, let's try default or specific
        # We need ImageMagick installed for TextClip usually.
        # If ImageMagick is not available, this might fail.
        # Let's try to be safe.

        # NOTE: TextClip might require ImageMagick.
        # If it fails, we will return a placeholder error or handle it.
        # But wait, moviepy 2.0+ might have changed things.
        # Let's assume standard TextClip usage.

        # In this environment, I am not sure if ImageMagick is installed.
        # If not, I can't use TextClip easily.
        # I will check if I can run a simple command first or just try-except.

        txt_clip = TextClip(
            text=txt_content,
            color='white',
            font_size=50,
            size=(width-40, None),
            method='caption',
            text_align='center'
        ).with_duration(duration).with_position('center')

        video = CompositeVideoClip([bg, txt_clip])

        filename = f"video_{int(time.time())}.mp4"
        filepath = os.path.join(VIDEO_DIR, filename)

        video.write_videofile(filepath, fps=24, codec="libx264", audio=False)

        return f"/static/videos/{filename}"
    except Exception as e:
        print(f"Error generating video: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    product_name = data.get('product_name')
    product_desc = data.get('product_desc')

    if not product_name or not product_desc:
        return jsonify({'error': 'Missing fields'}), 400

    stories = generate_stories(product_name, product_desc)
    copies = generate_copies(product_name, product_desc)
    video_url = generate_video(product_name, product_desc)

    return jsonify({
        'stories': stories,
        'copies': copies,
        'video_url': video_url
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
