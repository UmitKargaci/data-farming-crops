"""
Module: farming_diary
This script simulates a farming diary where different crops (corn and rice) are grown, watered,
and checked for ripeness.
"""

from farm.corn import Corn
from farm.rice import Rice


print("\n\n📝 Day One: Corn")

corn = Corn()
corn.water()
print(f"The corn crop produced {corn.grains} grains")
if corn.ripe():
    print("The corn crop is ripe")
else:
    print("The corn crop is not ripe")



print("\n\n📝 Day Two: Rice")

rice = Rice()
rice.water()
rice.transplant()
print(f"The rice crop produced {rice.grains} grains")
if rice.ripe():
    print("The rice crop is ripe")
else:
    print("The rice crop is not ripe")
