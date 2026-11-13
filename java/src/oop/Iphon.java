package oop;

public class Iphon implements Phone {
    @Override
    public void call(String number) {
        System.out.println("calling using apple");
    }

    @Override
    public void text() {
        System.out.println("texting using apple");
    }

    @Override
    public void browseInternet() {
        System.out.println("browsing using apple");
    }

    @Override
    public void takePhotos() {
        System.out.println("take Photos using apple");
    }

}
