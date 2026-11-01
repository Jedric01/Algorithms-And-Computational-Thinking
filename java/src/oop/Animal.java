package oop;

public class Animal {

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
        System.out.println("animal constructor");
    }

    public void eat(){
        System.out.println("eating...");
    }
}
