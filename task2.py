# this is task2.py
import parser_data


def clean_data(data, num=None):
    print ("Write code to remove garbage data")


    print ("Create new file without garbage data and save it in data folder")
    file_name_clean = "walking_steps_clean.csv"
    if num is not None:
        file_name_clean = f"data/walking_steps_{num}_clean.csv"
        with open(file_name_clean, "w") as f:
            f.write("time,X,Y,Z\n")
            # write your cleaned data to the file



def main():
    # Get data
    for i in [1,2]:
        file_name = f"walking_steps_{i}.csv" # Change to your file name
        data = parser_data.get_data(file_name) #data -- time,X,Y,Z
        clean_data(data, i)
        newdata = parser_data.get_data(f"walking_steps_{i}_clean.csv")

        # Plot original and clean data


if __name__== "__main__":
    main()

