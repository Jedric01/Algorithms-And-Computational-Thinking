package oop;

public class Animal extends Object {

    public String name;
    public int age;
    public int height;
    private int x;

//    public Animal(String name, int age, int height) {
//        this.name = name;
//        this.age = age;
//        this.height = height;
//    }

    public Animal(){

    }

    @Override
    public boolean equals(Object otherObject) {
        if(otherObject instanceof  Animal){
            Animal otherAnimal = (Animal) otherObject;
            return this.name == otherAnimal.name && this.age == otherAnimal.age && this.height == otherAnimal.height;
        }
        return super.equals(otherObject);
    }

    public void eat(){
        System.out.println("eating...");
    }
}
