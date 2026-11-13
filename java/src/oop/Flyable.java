package oop;

public interface Flyable {

    public void fly();
    public default void foo(){};

}
