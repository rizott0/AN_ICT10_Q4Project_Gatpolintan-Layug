from pyscript import document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I'm {self.name} from section {self.section}. My favorite subject is {self.favorite_subject}."

c1 = Classmate("Riz", "Ruby", "Band")
c2 = Classmate("Janine", "Ruby", "Writing")
c3 = Classmate("Zoe", "Emerald", "History")
c4 = Classmate("Unknown", "Emerald", "ICT")
c5 = Classmate("Cassie", "Emerald", "Mathematics")

classmate_list = [c1, c2, c3, c4, c5]

def display_all():
    output_div = document.getElementById("output-list")
    output_div.innerHTML = "" 
    
    for student in classmate_list:
        p = document.createElement("p")
        p.innerText = student.introduce()
        output_div.appendChild(p)

def add_classmate(event):
    name_in = document.getElementById("name_in").value
    sec_in = document.getElementById("sec_in").value
    sub_in = document.getElementById("sub_in").value

    if name_in and sec_in and sub_in:
        new_student = Classmate(name_in, sec_in, sub_in)
        classmate_list.append(new_student)
        
        document.getElementById("name_in").value = ""
        document.getElementById("sec_in").value = ""
        document.getElementById("sub_in").value = ""
        
        display_all()

display_all()
