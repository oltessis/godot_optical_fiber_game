shader_type spatial; 

uniform sampler3D volume_tex; 
uniform float scale = 1.0; 

varying vec3 local_pos; 

void vertex() {
	local_pos = VERTEX; 
}

void fragment() {
	vec3 p = fract(local_pos * scale + vec3(0.5));
	vec3 col = texture(volume_tex, p).rgb; 
	
	ALBEDO = col; 
	ROUGHNESS = 0.8;
}