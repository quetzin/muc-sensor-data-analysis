import math

from scipy.linalg import sqrtm

import parser_data
from plot_data import plot_data

def vector_magnitude(x,y,z):
    magnitude = math.sqrt(x ** 2 + y ** 2 + z ** 2)
    return magnitude


def clean_data(data):
    print ("Write code to remove garbage data")
    filtered_data = [] #empty list to store results

    #print (data)
    for timestamp, x_axis, y_axis, z_axis in data:
        #print(f"Timestamp: {timestamp}, x_axis: {x_axis}, y_axis: {y_axis}, z_axis: {z_axis}")
        if 8.0 <= timestamp <= 35.0:
            filtered_data.append((timestamp, x_axis, y_axis, z_axis, vector_magnitude(x_axis,y_axis,z_axis)))

    #print(f"Filtered data: {filtered_data}")
    print ("Create new file without garbage data and save it in data folder")
    file_name_clean = "walking_steps_clean_2_magnitude.csv"
    file_path = 'data/'+file_name_clean

    #format the list to a str
    lines = []
    for timestamp, x_axis, y_axis, z_axis, acc in filtered_data:
        line = f"{timestamp},{x_axis},{y_axis},{z_axis},{acc}\n"
        lines.append(line)

    #join lines into single str
    output_str = "".join(lines)

    try:
        with open(file_path, 'w') as file:
            file.write(output_str)
            print(f"File {file_name_clean} has been created")
    except FileNotFoundError:
        print(f"Error: Folder 'data' not found.")



def main():
    # Get data
    file_name = "walking_steps_2.csv"  # Change to your file name
    data = parser_data.get_data(file_name) #data -- time,X,Y,Z
    clean_data(data)
    #data = parser_data.get_data("walking_steps_clean_2.csv")
    plot_data(data)

if __name__== "__main__":
  main()

