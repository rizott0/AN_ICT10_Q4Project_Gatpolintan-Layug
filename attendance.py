import numpy as np
import matplotlib.pyplot as plt
from pyscript import display, document


absences_data = np.zeros(5)
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

def update_and_show(event):
    day_index = int(document.getElementById("day").value)
    num_absences = int(document.getElementById("absences").value)
    
    absences_data[day_index] = num_absences
    
    plt.close('all') 
    fig, ax = plt.subplots(figsize=(7, 4))
    
    ax.plot(days, absences_data, 'o-', linewidth=2)
    
    ax.set_title("Weekly Attendance (Absences)")
    ax.set_xlabel("Day")
    ax.set_ylabel("Number of Absences")
    ax.grid(True, linestyle='-', alpha=0.7) 
    ax.set_ylim(bottom=0) 
    
    output_div = document.getElementById("plot-area")
    output_div.innerHTML = "" 
    display(fig, target="plot-area")