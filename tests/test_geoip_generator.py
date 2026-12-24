import os, sys
# Ensure the repository root is on sys.path so that geoip_generator can be imported.
repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(repo_root)
import unittest
import ipaddress
from geoip_generator import parse_cidr_list, generate_rsc, network_count

SAMPLE_CONTENT = """
# Comment line
2.16.20.0/23
2.16.53.0/24
5.1.41.0/24
5.1.47.128/26
invalid.cidr
2001:db8::/32
"""

class TestGeoIPGenerator(unittest.TestCase):
    def test_parse_cidr_list_valid(self):
        nets = parse_cidr_list(SAMPLE_CONTENT)
        # should raise ValueError for invalid lines, so parsing stops before that line.
        self.assertTrue(any(isinstance(n, ipaddress.IPv4Network) and str(n)=='2.16.20.0/23' for n in nets))
        self.assertEqual(len(nets), 4)

    def test_generate_rsc_format(self):
        nets=[ipaddress.IPv4Network('2.16.20.0/23')]
        rsc=generate_rsc(nets)
        self.assertTrue(rsc.startswith("/ip firewall address-list\n"))
        self.assertIn("add address=2.16.20.0/23", rsc)

    def test_network_count(self):
        nets=[ipaddress.IPv4Network('2.16.20.0/23')]
        self.assertEqual(network_count(nets), 512)

if __name__ == '__main__':
    unittest.main()
