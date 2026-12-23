"""Rice sınıfı"""
from farm.crop import Crop
class Rice(Crop):
    """Pirinç ekini"""

    def water(self):
        """Sulandığında 5 grain ekler"""
        self.grains += 5

    def transplant(self):
        """Fide dikilince 10 grain ekler"""
        self.grains += 10
