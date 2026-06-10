
#include "cylinder_params.h"

void CylinderParams::_bind_methods() {
	ClassDB::bind_method(D_METHOD("set_radius", "radius"), &CylinderParams::set_radius);
	ClassDB::bind_method(D_METHOD("get_radius"), &CylinderParams::get_radius);
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "radius"), "set_radius", "get_radius");

	ClassDB::bind_method(D_METHOD("set_height", "height"), &CylinderParams::set_height);
	ClassDB::bind_method(D_METHOD("get_height"), &CylinderParams::get_height);
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "height"), "set_height", "get_height");
}

void CylinderParams::set_radius(double p_radius) {
	radius = p_radius;
}

double CylinderParams::get_radius() const {
	return radius;
}

void CylinderParams::set_height(double p_height) {
	height = p_height;
}

double CylinderParams::get_height() const {
	return height;
}
