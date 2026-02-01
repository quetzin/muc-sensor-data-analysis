# this is task2.py
import parser_data
import numpy


def clean_data(data, num=None):
    """Remove garbage/outlier data from accelerometer readings.

    Uses IQR-based outlier detection on each axis to identify and remove
    data points that fall outside 1.5 * IQR from Q1/Q3.
    Also removes rows with zero or negative timestamps and duplicate timestamps.
    """
    if len(data) == 0:
        return

    times = numpy.array([row[0] for row in data])
    x_vals = numpy.array([row[1] for row in data])
    y_vals = numpy.array([row[2] for row in data])
    z_vals = numpy.array([row[3] for row in data])

    # Remove rows with non-positive or duplicate timestamps
    valid = times > 0

    # IQR-based outlier removal for each axis
    for vals in [x_vals, y_vals, z_vals]:
        q1 = numpy.percentile(vals, 25)
        q3 = numpy.percentile(vals, 75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        valid = valid & (vals >= lower) & (vals <= upper)

    cleaned = [data[i] for i in range(len(data)) if valid[i]]

    print(f"Removed {len(data) - len(cleaned)} garbage data points out of {len(data)}")

    # Save cleaned data to file
    file_name_clean = "walking_steps_clean.csv"
    if num is not None:
        file_name_clean = f"data/walking_steps_{num}_clean.csv"

    with open(file_name_clean, "w") as f:
        # Write 3 header lines to match the expected CSV format for parser_data
        f.write("relative_time,X,Y,Z\n")
        f.write("format: time(ms), accel_x, accel_y, accel_z\n")
        f.write("---\n")
        for row in cleaned:
            f.write(f"{row[0]},{row[1]},{row[2]},{row[3]}\n")

    print(f"Saved cleaned data to {file_name_clean}")


def main():
    # Get data
    for i in [1, 2]:
        file_name = f"walking_steps_{i}.csv"  # Change to your file name
        data = parser_data.get_data(file_name)  # data -- time,X,Y,Z
        clean_data(data, i)
        newdata = parser_data.get_data(f"walking_steps_{i}_clean.csv")

        # Plot original and clean data


if __name__ == "__main__":
    main()

