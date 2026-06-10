@tool
extends MeshInstance3D

@onready var controls = $"../CanvasLayer/Control" 

@export var radius: float = 0.5 
@export var height: float = 2.0 

func _ready():
	controls.radius_changed.connect(_on_radius_changed)
	rebuild() 

func _on_radius_changed(value):
	radius=value	
	rebuild()

func rebuild(): 
	var cylinder = CylinderMesh.new() 
	cylinder.top_radius = radius  
	cylinder.bottom_radius = radius  
	cylinder.height = height	
	cylinder.radial_segments = 32	
	mesh = cylinder
