
#ifndef CYLINDER_PARAMS_H 
#define CYLINDER_PARAMS_H 

#include <godot_cpp/classes/ref_counted.hpp>
#include <godot_cpp/core/class_db.hpp>

using namespace godot; 

class CylinderParams : public RefCounted {
    GDCLASS(CylinderParams, RefCounted);

private: 
  double radius = 0.5;
  double height = 2.0; 

protected: 
  static void _bind_methods();

public: 
  void set_radius(double p_radius);
  double get_radius() const; 

  void set_height(double p_height);
  double get_height() const; 

  CylinderParams() {}
  ~CylinderParams() {}
}; 

#endif


