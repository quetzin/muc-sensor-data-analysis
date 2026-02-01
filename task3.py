from plot_data import plot_data
import parser_data
import numpy
from util import vector_magnitude, moving_average


def count_steps(data):
    print("Accelerometer data graph")
    plot_data(data)
    num_steps = 0

    # Extract (x, y, z) from the data (dropping time column)
    xyz = [(row[1], row[2], row[3]) for row in data]

    # Calculate vector magnitude of acceleration
    magnitude = vector_magnitude(xyz)

    # Apply moving average filter to smooth the signal
    window_size = 15
    filtered = moving_average(magnitude, window_size)

    # Use peak detection to count steps
    # A step is detected when the signal crosses above the mean and then back down
    mean_val = numpy.mean(filtered)
    threshold = mean_val + 0.3 * numpy.std(filtered)

    above = filtered > threshold
    # Count transitions from below threshold to above threshold (rising edges)
    for i in range(1, len(above)):
        if above[i] and not above[i - 1]:
            num_steps += 1

    return num_steps


def main():
    # Get data
    file_name = "test.csv"  # Change to your file name
    data = parser_data.get_data(file_name)
    number_of_steps = count_steps(data)
    print("Number of steps counted are :{0:d}".format(number_of_steps))


if __name__ == "__main__":
    main()

