
#include "my_player.h"
#include <godot_cpp/classes/input.hpp>
#include <godot_cpp/core/class_db.hpp>

using namespace godot;

void MyPlayer::_bind_methods() {
	ClassDB::bind_method(D_METHOD("set_parameter1", "g"), &FiberVariables::set_parameter1);
	ClassDB::bind_method(D_METHOD("get_parameter1"), &FiberVariables::get_parameter1);
	ClassDB::bind_method(D_METHOD("set_parameter2", "g"), &FiberVariables::set_parameter2);
	ClassDB::bind_method(D_METHOD("get_parameter2"), &FiberVariables::get_parameter2);
	ClassDB::bind_method(D_METHOD("set_parameter3", "g"), &FiberVariables::set_parameter3);
	ClassDB::bind_method(D_METHOD("get_parameter3"), &FiberVariables::get_parameter3);
	ClassDB::bind_method(D_METHOD("set_parameter4", "g"), &FiberVariables::set_parameter4);
	ClassDB::bind_method(D_METHOD("get_parameter4"), &FiberVariables::get_parameter4);
	ClassDB::bind_method(D_METHOD("set_parameter5", "g"), &FiberVariables::set_parameter5);
	ClassDB::bind_method(D_METHOD("get_parameter5"), &FiberVariables::get_parameter5);
	ClassDB::bind_method(D_METHOD("set_image", "img"), &FiberVariables::set_image);
	ClassDB::bind_method(D_METHOD("get_image"), &FiberVariables::get_image);

	ADD_PROPERTY(PropertyInfo(Variant::OBJECT, "image", PROPERTY_HINT_RESOURCE_TYPE, "Image"),"set_image","get_image");
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "g1"), "set_parameter1", "get_parameter1");
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "g2"), "set_parameter1", "get_parameter2");
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "g3"), "set_parameter1", "get_parameter3");
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "g4"), "set_parameter1", "get_parameter4");
	ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "g5"), "set_parameter1", "get_parameter5");


}


		void FiberVariables::set_parameter1(float g1){
			
		}
    float FiberVariables::get_parameter1() const{

		}
    void FiberVariables::set_parameter2(float g2){

		 }
    float FiberVariables::get_parameter2() const{

		}
    void FiberVariables::set_parameter3(float g3){

		}
    float FiberVariables::get_parameter3() const{

		}
    void FiberVariables::set_parameter4(float g4){

		}
    float FiberVariables::get_parameter4() const{

		}
    void FiberVariables::set_parameter5(float g5){

		}
    float FiberVariables::get_parameter5() const{

		}
    void FiberVariables::set_image(Ref<Image> img){
			image = img;
		}
    FiberVariables::Ref<Image> get_image() const{
			return image;
		}

    FiberVariables::FiberVariables(){

		}










