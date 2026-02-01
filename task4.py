import parser_data
from plot_data import plot_data
import numpy
from util import vector_magnitude, moving_average


def segment_climbing_walking(data):
    '''
    While collecting data on stairs there were times when you were also walking rather than climbing
    It is important to remove the parts from the data where you were walking in between the flight of stairs
    Write your own algorithm to find segments in data which corresponds to climbing only

    This functions returns
    List of tuples (x,y,z) which corresponds to climbing only.
    i.e. remove data points from the original data which corresponds to walking

    Algorithm:
    - Compute vector magnitude and apply moving average smoothing
    - Use a sliding window to compute local variance of the smoothed signal
    - Climbing segments have higher variance due to vertical motion
    - Classify each window as climbing if its variance exceeds a threshold
    '''

    print('segment_climbing_walking')
    plot_data(data)

    # Extract (x, y, z) and compute magnitude
    xyz = [(row[1], row[2], row[3]) for row in data]
    magnitude = vector_magnitude(xyz)
    smoothed = moving_average(magnitude, 10)

    # Sliding window variance to detect activity changes
    window_size = 50
    half_window = window_size // 2
    variances = numpy.zeros(len(smoothed))

    for i in range(len(smoothed)):
        start = max(0, i - half_window)
        end = min(len(smoothed), i + half_window)
        variances[i] = numpy.var(smoothed[start:end])

    # Climbing has higher variance than flat walking
    # Use a threshold based on the overall distribution of variances
    var_threshold = numpy.percentile(variances, 50)

    climbing_data = []
    for i in range(len(data)):
        if i < len(variances) and variances[i] > var_threshold:
            climbing_data.append(data[i])

    print(f"Segmented {len(climbing_data)} climbing points from {len(data)} total points")
    return climbing_data


def count_steps(data):
    print('count_steps')
    num_steps = 0

    if len(data) == 0:
        return 0

    # Extract (x, y, z) and compute magnitude
    xyz = [(row[1], row[2], row[3]) for row in data]
    magnitude = vector_magnitude(xyz)

    # Apply moving average to smooth the signal
    window_size = 15
    filtered = moving_average(magnitude, window_size)

    # Peak detection for stair steps
    # Stair climbing has a distinct pattern - use threshold crossing
    mean_val = numpy.mean(filtered)
    threshold = mean_val + 0.3 * numpy.std(filtered)

    above = filtered > threshold
    for i in range(1, len(above)):
        if above[i] and not above[i - 1]:
            num_steps += 1

    return num_steps


def main():
    # Get data
    file_name = "test.csv"  # Change this to your data file name
    data = parser_data.get_data(file_name)
    segmented_data = segment_climbing_walking(data)
    number_of_steps = count_steps(segmented_data)
    print("Number of steps counted are :{0:d}".format(number_of_steps))


if __name__ == "__main__":
    main()
