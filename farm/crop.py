"""Crop sınıfı"""

class Crop:
    """Tüm ekinlerin ortak sınıfı"""

    def __init__(self):
        self.grains = 0

    def ripe(self):
        """En az 15 grain varsa True döner"""
        return self.grains >= 15
