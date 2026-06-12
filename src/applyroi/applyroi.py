
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "numpy",
#     "roifile",
#     "matplotlib",
# ]
# ///

import numpy as np
from roifile import ImagejRoi
from matplotlib.path import Path

def apply_polygon_roi_to_datacube(datacube, roi_path):
    """
    Extracts data from `datacube` inside the polygon specified by the ImageJ ROI file.
    
    Parameters
    ----------
    datacube : np.ndarray, shape (256, 256, 256)
        The TCSPC datacube with dimensions: (x, y, tau).
    roi_path : str
        Path to the .roi file defining the polygon ROI.
    
    Returns
    -------
    extracted_data : np.ndarray, shape (N, 256)
        A 2D array where each row corresponds to one pixel within
        the ROI (in x-y), and columns correspond to the 256 time bins.
        N is the number of pixels inside or on the boundary of the ROI.
    """
    # 1. Read the polygon ROI from the file
    roi = ImagejRoi.fromfile(roi_path)
    
    # 2. Obtain the (x, y) coordinates of the polygon from the ROI
    #    Note: roifile's coordinates are usually in (y, x) order,
    #    depending on how the ROI was saved.
    #    The `roi.coordinates()` returns a list of (y, x) pairs by default.
    polygon_coords = roi.coordinates()
    
    # Convert the ROI's (y, x) -> (x, y) if needed
    # If your ROI is indeed (y, x), just swap for consistent indexing:
    polygon_coords_xy = np.column_stack([polygon_coords[:, 1], polygon_coords[:, 0]])
    
    # 3. Create a Path object from the polygon vertices
    polygon_path = Path(polygon_coords_xy)
    
    # 4. Generate all (x, y) pixel coordinate pairs in the 256x256 image
    x_grid, y_grid = np.meshgrid(np.arange(datacube.shape[0]),
                                 np.arange(datacube.shape[1]),
                                 indexing='ij')  # x first, y second
    # Flatten to a list of points
    points = np.column_stack([x_grid.ravel(), y_grid.ravel()])
    
    # 5. Determine which points lie inside (or on) the polygon
    #    contains_points checks strictly inside by default. If you want to
    #    include boundary points, you can use `contains_points(..., radius=-0.5)`
    mask_flat = polygon_path.contains_points(points, radius=-0.5)
    
    # Reshape the mask back to 2D (256 x 256)
    mask_2d = mask_flat.reshape(datacube.shape[0], datacube.shape[1])
    
    # 6. Apply the mask along the x-y plane to extract the tau dimension
    #    `datacube` is shape (256, 256, 256).
    #    Using Boolean indexing on the first two dimensions keeps the last dimension intact.
    #    The result is shape (N, 256), where N is the number of "True" pixels in the mask.
    extracted_data = datacube[mask_2d, :]  # shape = (N, 256)
    
    return extracted_data

# --------------------------
# Example usage (pseudo-code)
# --------------------------
if __name__ == "__main__":
    # Suppose datacube is your 256 x 256 x 256 array
    # e.g., datacube = np.random.rand(256, 256, 256)
    datacube = np.random.rand(256, 256, 256)
    
    # Path to your ImageJ/FIJI polygon ROI
    roi_file_path = "path/to/your_polygon.roi"
    
    # Extract data within ROI
    roi_data = apply_polygon_roi_to_datacube(datacube, roi_file_path)
    
    print("Shape of ROI-extracted data:", roi_data.shape)
    # -> e.g. (N, 256)

    print("Hello from applyroi!")
    print("Testing with no framework")
    print(_get_SPC_ROI_from_file("test_roi.roi.txt"))
    print("Testing with single roi")
    print(load_SPC_ROIs_from_file("test_roi.roi.txt"))
    print("Testing with multiple rois")
    print(load_SPC_ROIs_from_file("test_rois.roi.txt"))
    return


if __name__ == "__main__":
    main()
