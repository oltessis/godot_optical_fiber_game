
#pragma once

#include <godot_cpp/classes/resource.hpp>
#include <godot_cpp/classes/image.hpp>
#include <godot_cpp/classes/texture2d.hpp>

using namespace godot;

class FiberVariables : public Resource {
  GDCLASS(FiberVariables, Resource);

  private:
    float parameter1 = 2.0;
    float parameter2 = 2.0;
    float parameter3 = 2.0;
    float parameter4 = 2.0;
    float parameter5 = 2.0;
 
    Ref<Image> image;

  protected:
    static void _bind_methods();


  public:
    void set_parameter1(float g);
    float get_parameter1() const;
     void set_parameter2(float g);
    float get_parameter2() const;
    void set_parameter3(float g);
    float get_parameter3() const;
    void set_parameter4(float g);
    float get_parameter4() const;
    void set_parameter5(float g);
    float get_parameter5() const;

    void set_image(Ref<Image> img);
    Ref<Image> get_image() const;

    FiberVariables();
};
