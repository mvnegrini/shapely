import numpy as np

import shapely
from shapely.affinity import translate
from shapely.geometry import Point


def test_translate_array():
    empty = shapely.from_wkt("POINT Z EMPTY")
    geometries = np.array([[Point(1, 2), Point(3, 4, 5)], [empty, None]])

    result = translate(geometries, xoff=10, yoff=-2, zoff=7)

    assert result.shape == geometries.shape
    assert result[0, 0] == Point(11, 0)
    assert result[0, 1] == Point(13, 2, 12)
    assert result[1, 0].wkb == empty.wkb
    assert result[1, 1] is None
    assert geometries[0, 0] == Point(1, 2)


def test_translate_array_like():
    result = translate([Point(1, 2), Point(3, 4)], xoff=5)

    np.testing.assert_array_equal(result, [Point(6, 2), Point(8, 4)])
    assert translate([]).shape == (0,)
