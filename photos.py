from pyscript import document

class GalleryItem:
    def __init__(self, name, description, image_src):
        self.name = name
        self.description = description
        self.image_src = image_src

    def get_html(self):
        return f"""
            <img src="{self.image_src}" alt="Gallery Image">
            <div class="gallery-content">
                <h3>{self.name}</h3>
                <p>{self.description}</p>
            </div>
        """

g1 = GalleryItem("Alysia", "Mini Food Mart", "minimart.png")
g2 = GalleryItem("Janine", "Glee Club", "glee.jpg")
g3 = GalleryItem("Zoe", "Sports Intramurals", "intra.JPG")
g4 = GalleryItem("Ryan", "Joint Camp-Out", "jco.jpg")
g5 = GalleryItem("Cassie", "Buwan ng Wika", "wika.png")
g6 = GalleryItem("Sheena", "Poetry Festival", "poem.png")

gallery_list = [g1, g2, g3, g4, g5, g6]

def display_gallery():
    grid_div = document.querySelector(".gallery-grid")
    grid_div.innerHTML = ""
    
    for item in gallery_list:
        item_box = document.createElement("div")
        item_box.className = "gallery-item"
        item_box.innerHTML = item.get_html()
        grid_div.appendChild(item_box)

display_gallery()