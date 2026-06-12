# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "numpy",
# ]
# ///

import sys
sys.path.append('src')
import os
#sys.path.append(os.path.abspath('../getROI')) # Current location of the getROI.py file.
import unittest
import numpy as np
from applyROI import apply_polygon_roi_to_datacube, _get_SPC_ROI_from_file

class TestGetROI(unittest.TestCase):
    def test_single_ROI(self):
        # Assuming test_roi.roi.txt contains one ROI with known output
        expected_output = np.array([[256, 1], [236, 57], [191, 1]])  # Example output
        result = _get_SPC_ROI_from_file('data/test_files/test_roi.roi.txt')
        np.testing.assert_array_equal(result, expected_output)

    def test_multiple_ROIs(self):
        # Assuming test_rois.roi.txt contains multiple ROIs
        expected_output = [np.array([[256, 1], [236, 57], [191, 1]]), np.array([[256, 1], [236, 57], [191, 1]]), np.array([[256, 1], [236, 57], [191, 1]])]  # Example outputs
        result = load_SPC_ROIs_from_file('data/test_files/test_rois.roi.txt')
        for res, exp in zip(result, expected_output):
            np.testing.assert_array_equal(res, exp)

    def test_no_ROIs(self):
        # Test empty file scenario
        expected_output = np.array([])  # Expected empty array for no ROIs
        result = load_SPC_ROIs_from_file('data/test_files/empty_file.roi.txt')
        np.testing.assert_array_equal(result, expected_output)

# Run the tests
if __name__ == '__main__':
    unittest.main()