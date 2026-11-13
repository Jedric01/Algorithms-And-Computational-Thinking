package oop;

public abstract class Plane {

    private String name;
    private String model;
    private String engine;

    public abstract void fly();

    public void refuel() {
        System.out.println("refueling...");
    }
}
