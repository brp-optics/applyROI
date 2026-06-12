# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "numpy",
# ]
# ///

import numpy as np

def load_SPC_ROIs_from_file(filename:str) -> list[np.ndarray]:
    """Given a file containing one or more SPCImage formatted ROIs, return a list of arrays of coordinates."""
    # read until "*"
    # Count occurrences of "*" in file to determine number of ROIs:
    roi_init_lines=[]
    roi_terminating_lines=[]

    with open(filename, 'r') as fh:
        for index,line in enumerate(fh):
            if '*' in line:
                roi_terminating_lines.append(index)
            if 'x y' in line:
                roi_init_lines.append(index)
    numROIs = len(roi_terminating_lines)

    if numROIs == 1:
        return [ _get_SPC_ROI_from_file(filename) ]
    elif numROIs >= 1:
        output = []
        data = _get_SPC_ROI_from_file(filename)
        # Data will have dropped all the invalid lines (invalid_raise=False), including "x y" and "*"
        # Track cumulative position in "data" and the size of each ROI's data chunk:
        cumulative_posn_in_data=0
        for index in range(min(len(roi_init_lines), len(roi_terminating_lines))):
            assert(roi_init_lines[index] < roi_terminating_lines[index])
            # Length of a data chunk is length of the data minus the "x y" and "*" lines:
            len_data = roi_terminating_lines[index] - roi_init_lines[index] - 2
            output.append(data[cumulative_posn_in_data:cumulative_posn_in_data+len_data , :])
            cumulative_posn_in_data += len_data
        return output
    else: #numROIs == 0
        return np.array([], dtype="int")

def _get_SPC_ROI_from_file(fn:str) -> np.ndarray:
    """Given a string containing a single SPCImage formatted ROI, convert that to an array of coordinates.
    Array is formatted in two columns, x-coordinates and y-coordinates.
    SPCImage uses (1,1) as the bottom-left corner of the image and proceeds in the order in which points were drawn.
    """
    #  SPCImage ROIs start with the line "x y", which doesn't have the same delimiter as the rest of the file,
    # so we skip this line with skip_header=1.
    # SPCImage ROIs end in "*", which is ignored by invalid_raise=False.


    # The invalid_raise=False flag converts errors to warnings, but for this specific case that's behavior we want.
    import warnings
    
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        data = np.genfromtxt(fn, skip_header=1, dtype=int, delimiter=',', invalid_raise=False)
    return data

def main():
    print("Hello from getroi!")
    print("Testing with no framework")
    print(_get_SPC_ROI_from_file("test_roi.roi.txt"))
    print("Testing with single roi")
    print(load_SPC_ROIs_from_file("test_roi.roi.txt"))
    print("Testing with multiple rois")
    print(load_SPC_ROIs_from_file("test_rois.roi.txt"))
    return


if __name__ == "__main__":
    main()

