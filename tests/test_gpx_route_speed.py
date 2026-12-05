"""Protect route geometry/metadata when making export speed explicit."""
import importlib.util
from pathlib import Path
import unittest
from xml.dom import minidom

spec = importlib.util.spec_from_file_location(
    "gpx_speed", Path(__file__).resolve().parents[1] / "scripts/gpx-route-speed.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

FIXTURE = b'''<gpx xmlns="http://www.topografix.com/GPX/1/1"
xmlns:opencpn="http://www.opencpn.org" version="1.1">
<rte><name>TEST</name><extensions><opencpn:guid>fixture-route</opencpn:guid>
</extensions><rtept lat="0.125" lon="0.25"><name>A</name>
<extensions><opencpn:rte_properties planned_speed="3.5"/></extensions></rtept>
<rtept lat="0.5" lon="0.75"><name>B</name></rtept></rte>
<rte><name>OTHER</name><extensions/></rte></gpx>'''


class ExportSpeedTest(unittest.TestCase):
    def test_only_route_speed_added(self):
        result = module.explicit_speed(FIXTURE, "TEST", "5")
        before = minidom.parseString(FIXTURE)
        after = minidom.parseString(result)
        speed = after.getElementsByTagName("opencpn:planned_speed")
        self.assertEqual(len(speed), 1)
        self.assertEqual(speed[0].firstChild.data, "5")
        speed[0].parentNode.removeChild(speed[0])
        self.assertEqual(before.toxml(), after.toxml())

    def test_existing_speed_never_silently_replaced(self):
        corrected = module.explicit_speed(FIXTURE, "TEST", "5")
        self.assertEqual(module.explicit_speed(corrected, "TEST", "5.0"), corrected)
        with self.assertRaises(ValueError):
            module.explicit_speed(corrected, "TEST", "6")

    def test_route_must_match_once(self):
        with self.assertRaises(ValueError):
            module.explicit_speed(FIXTURE, "MISSING", "5")
        duplicate = FIXTURE.replace(b"<name>OTHER</name>", b"<name>TEST</name>")
        with self.assertRaises(ValueError):
            module.explicit_speed(duplicate, "TEST", "5")

    def test_invalid_speeds(self):
        for value in ("0", "-1", "NaN", "Infinity"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.explicit_speed(FIXTURE, "TEST", value)


if __name__ == "__main__":
    unittest.main()
