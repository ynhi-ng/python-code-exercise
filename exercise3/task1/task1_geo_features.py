from abc import ABC
from dataclasses import dataclass

@dataclass
class Location:
    Y: int = 0
    X: int = 0

    def __str__(self):
        return f"({self.Y},{self.X})"

@dataclass
class Size:
    height: int = 0
    width: int = 0


class GeoFeature(ABC):
    """
    Abstract base class for the geo feature class below. GeoFeature will initiate common attributes that
    other geo features implement (location,name, measurement)
    """
    
    def __init__(self,location:Location,name:str,measurement:int, feature_type:str):
        """
        Initialize geo feature with attributes:location, name, measurement,feature_type
        """
        self.location = location
        self.name = name
        self.measurement = measurement
        self.feature_type = feature_type
        #Initiate an explored attribute to flag if the geo features have been explored or not.Set False as an initial state
        self.explored = False
    
    def __str__(self):
        """
        Return string representation for the geo feature
        """
        return f"{self.location} , {self.feature_type} , {self.name} , {self.measurement}"


class Mountain(GeoFeature):
    """
    class Mountain represents mountain geo feature with attribute inherit from GeoFeature.
    Attributes include location,name, and height (mountain specs)
    """
    
    def __init__(self,location:Location, name:str , height:int):
        """
        Initialize the mountain with location, name and height
        """
        super().__init__(location, name, height, "mountain")

    def get_height(self)-> int:
        return self.measurement #Get the height of the mountain   


class Lake(GeoFeature):
    """
    class Lake represents lake geo feature with attribute inherit from GeoFeature.
    Attributes include location,name, and depth(lake specs)   
    """
    def __init__(self,location:Location, name:str , depth:int):
        """
        Initialize the lake with location, name and depth
        """
        super().__init__(location, name, depth, "lake")

    def get_depth(self)-> int:
        return self.measurement #Get the depth of the lake


class Crater(GeoFeature):
    """
    class Crater represents crater geo feature with attribute inherit from GeoFeature.
    Attributes include location,name, and perimeter(crater specs)
    """
    def __init__(self,location:Location, name:str , perimeter:int):
        """
        Initialize the crater with location, name and perimeter
        """
        super().__init__(location, name, perimeter, "crater")

    def get_perimeter(self)-> int:
        return self.measurement  #Get the perimeter of the crater

