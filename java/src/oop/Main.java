package oop;

import java.io.IOException;

public class Main {

    public static void main(String[] args) {

        Animal a = new Animal();

        a.name = "Charlie";
        a.age = 5;
        a.height = 170;


        Animal b = new Animal();

        b.name = "Charlie";
        b.age = 5;
        b.height = 170;

        System.out.println(a.equals(b));


    }
}
