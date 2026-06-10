@tool
extends CSGPolygon3D

@export var floor_length: float = 20.0
@export var width: float = 8.0
@export var thickness: float = 0.2
@export var curve_segments: int = 32

func _ready():
	rebuild()

func _process(_delta):
	if Engine.is_editor_hint():
		rebuild()

func rebuild():
	var pts: PackedVector2Array = []
	var r = width * 0.5
	
	# Left side (flat end)
	pts.append(Vector2(0, -r))
	pts.append(Vector2(floor_length, -r))
	
	# Semicircle on the far end
	for i in range(curve_segments + 1):
		var t = PI * (float(i) / curve_segments) - PI / 2.0
		var x = floor_length + cos(t) * r
		var y = sin(t) * r
		pts.append(Vector2(x, y))
	
	# Back to top left
	pts.append(Vector2(0, r))
	
	polygon = pts
	mode = CSGPolygon3D.MODE_DEPTH
	depth = thickness
	
	# Rotate so it lies flat like a floor
	rotation_degrees = Vector3(90, 0, 0)
