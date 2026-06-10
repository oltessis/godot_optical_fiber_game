extends MeshInstance3D

@export var source_image: Texture2D
@export var depth: int = 32

@onready var mat := material_override as ShaderMaterial

func _ready():
	print("mat = ", mat)
	print("source_image = ", source_image)

	if source_image and mat:
		var tex3d = make_3d_texture_from_image(source_image, depth)
		mat.set_shader_parameter("volume_tex", tex3d)

func make_3d_texture_from_image(tex: Texture2D, depth: int) -> ImageTexture3D:
	var src: Image = tex.get_image()

	# Step 1: make sure it's editable
	if src.is_compressed():
		var err = src.decompress()
		if err != OK:
			push_error("Failed to decompress source image.")
			return null

	# Step 2: force a standard raw format
	src.convert(Image.FORMAT_RGBA8)

	var w = src.get_width()
	var h = src.get_height()

	var slices: Array[Image] = []

	# Step 3: build completely fresh mipmap-free slices
	for z in range(depth):
		var img := Image.create(w, h, false, Image.FORMAT_RGBA8)

		for y in range(h):
			for x in range(w):
				img.set_pixel(x, y, src.get_pixel(x, y))

		slices.append(img)

	# Optional sanity check
	for i in range(slices.size()):
		if slices[i].has_mipmaps():
			push_error("Slice %d still has mipmaps somehow." % i)
			return null

	# Step 4: build the 3D texture
	var tex3d := ImageTexture3D.new()
	tex3d.create(Image.FORMAT_RGBA8, w, h, depth, false, slices)
	return tex3d
