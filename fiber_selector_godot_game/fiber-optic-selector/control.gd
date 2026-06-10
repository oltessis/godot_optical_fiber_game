extends Control

signal radius_changed(value: float)

@onready var radius_slider: HSlider = $VBoxContainer/RadiusSlider

func _ready() -> void:
	var params = CylinderParams.new() 
	params.radius = 1.2
	print("Radius", params.radius)
	radius_slider.min_value = 0.1
	radius_slider.max_value = 2.0
	radius_slider.step = 0.01
	radius_slider.value_changed.connect(_on_radius_slider_changed)

func _on_radius_slider_changed(value):
	radius_changed.emit(value)
	
