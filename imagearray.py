import os

folderpath = os.path.dirname(os.path.abspath(__file__))
def generate_image_gallery():
    path = str(input("Please enter the path to your chosen dir: "))
    while True:
        if os.path.isdir(path):
            break
        else:
            os.system('cls' if os.name == 'nt' else 'clear')
            path = str(input("That directory did not exist please re-enter: "))

    stylesheet = str(input("Please enter the css sheet you wish to use (type d for default): "))
    while True:
        if stylesheet == "d":
            stylesheet = "default.css"
        else:
            if os.path.isfile(stylesheet):
                root, extension = os.path.splitext(stylesheet)
                if extension == ".css":
                    break
                else:
                    stylesheet = str(input("The css file did not exist please re-enter: "))
                    os.system('cls' if os.name == 'nt' else 'clear')                
            else:
                stylesheet = str(input("The css file did not exist please re-enter: "))
                os.system('cls' if os.name == 'nt' else 'clear')

    OUTPUT_HTML = os.path.join(path, "Display.html")

    images = [x for x in os.listdir(path)
    if os.path.isfile(os.path.join(path, x)) and
    x.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.gif'))]
    
    videos = [z for z in os.listdir(path)
    if os.path.isfile(os.path.join(path, z)) and
    z.lower().endswith(('.mp4', '.mov'))]

    if not images and not videos:
        print("No valid images or videos found in the target directory.")
        return

    media_items = [(name, "image") for name in images] + [(name, "video") for name in videos]
    media_items.sort(key=lambda item: item[0].lower())

    image_js_array = ",".join([f"'{name}'" for name, t in media_items if t == "image"])

    with open(stylesheet, "r") as file:
        style = file.read()

    html_content = f"""
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
    {style}
    </style>
</head>
<body>

    <div class="gallery-grid">
    """

    for name, media_type in media_items:
        if media_type == "image":
            html_content += f"""
            <div class="gallery-item">
                <img src="{name}" alt="{name}" loading="lazy" onclick="openLightbox('{name}')">
            </div>"""
        else:
            html_content += f"""
            <div class="gallery-item">
                <video controls preload="metadata">
                    <source src="{name}" type="video/mp4">
                </video>
            </div>"""

    html_content += """

    </div>

    <div class="lightbox" id="lightbox" onclick="closeLightbox()">
        <span class="lightbox-close" onclick="closeLightbox()">&times;</span>
        <img id="lightbox-img" src="" alt="">
    </div>

    <script>
        const galleryImages = [
    """ + image_js_array + """
    ];

    let currentIndex = -1;

    function openLightbox(src) {
        currentIndex = galleryImages.indexOf(src);
        document.getElementById('lightbox-img').src = src;
        document.getElementById('lightbox').classList.add('active');
    }

    function closeLightbox() {
        document.getElementById('lightbox').classList.remove('active');
    }

    function showNext() {
        if (currentIndex === -1) return;
        currentIndex = (currentIndex + 1) % galleryImages.length;
        document.getElementById('lightbox-img').src = galleryImages[currentIndex];
    }

    function showPrev() {
        if (currentIndex === -1) return;
        currentIndex = (currentIndex - 1 + galleryImages.length) % galleryImages.length;
        document.getElementById('lightbox-img').src = galleryImages[currentIndex];
    }

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowRight') showNext();
        if (e.key === 'ArrowLeft') showPrev();
    });
    </script>

</body>
</html>
"""

    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
            f.write(html_content)

if __name__ == "__main__":
    generate_image_gallery()