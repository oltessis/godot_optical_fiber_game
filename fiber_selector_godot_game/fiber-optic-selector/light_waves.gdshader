shader_type spatial;
render_mode unshaded, cull_disabled, blend_mix, depth_draw_opaque;

uniform sampler3D volume_tex;
uniform float z_slice : hint_range(0.0, 1.0) = 0.5;
uniform float alpha_scale : hint_range(0.0, 2.0) = 0.08;
uniform float threshold : hint_range(0.0, 1.0) = 0.02;
uniform float emission_strength : hint_range(0.0, 5.0) = 1.2;

void fragment() {
    vec3 uvw = vec3(UV.x, UV.y, z_slice);
    vec4 tex = texture(volume_tex, uvw);

    // use brightness as intensity
    float intensity = dot(tex.rgb, vec3(0.3333));

    if (intensity < threshold) {
        discard;
    }

    ALBEDO = tex.rgb;
    ALPHA = intensity * alpha_scale;
    EMISSION = tex.rgb * emission_strength;
}