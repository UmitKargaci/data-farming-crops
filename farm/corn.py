"""Corn sınıfı"""
from farm.crop import Crop

class Corn(Crop):
    """Mısır ekini"""

    def water(self):
        """Sulandığında 10 grain ekler"""
        self.grains += 10
