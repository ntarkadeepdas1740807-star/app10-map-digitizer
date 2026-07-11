import numpy as np


def build_transform(gcps):
    """
    gcps = [
        {
            "x":100,
            "y":100,
            "lon":88.3639,
            "lat":22.5726
        },
        ...
    ]
    """

    if len(gcps) < 3:
        raise ValueError(
            "At least 3 control points required"
        )

    A = []
    B_lon = []
    B_lat = []

    for p in gcps:

        A.append([
            p["x"],
            p["y"],
            1
        ])

        B_lon.append(
            p["lon"]
        )

        B_lat.append(
            p["lat"]
        )

    A = np.array(A)

    B_lon = np.array(B_lon)
    B_lat = np.array(B_lat)

    lon_params = np.linalg.lstsq(
        A,
        B_lon,
        rcond=None
    )[0]

    lat_params = np.linalg.lstsq(
        A,
        B_lat,
        rcond=None
    )[0]

    return {
        "lon": lon_params.tolist(),
        "lat": lat_params.tolist()
    }


def pixel_to_geo(
    x,
    y,
    transform
):

    a, b, c = transform["lon"]
    d, e, f = transform["lat"]

    lon = a*x + b*y + c
    lat = d*x + e*y + f

    return lon, lat
