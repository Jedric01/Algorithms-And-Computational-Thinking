package oop;

import java.io.IOException;

public class Main {

    public static void main(String[] args) {

//        Medium b1 = new Book("HP", "JK");
//        Medium v1 = new Vinyl("vinly1", "artist-a", 30);
//
//
//        Catalog c = new Catalog();
//        c.addMedium(b1);
//        c.addMedium(v1);
//        c.listInfo();

//        Dog a = new Dog("snoopy", 12, 50);

//        Animal b = a;

//        int x = 10;
//        int y = 5;
//        int z = 0;

//        System.out.println(x - 2.0 * y + z);
//        System.out.println(x / (z - x - y));

//        System.out.println((x <= y <= z));

//        System.out.println(!((x <= 2*y) && (y <= 2*x)));

//        int n = 5;
//
//        int[] a = {0 , 0, 0};
//
//        int[] b = {1, 3, 5};
//
//        int N = 100;
//        for (int i = 0; i < N; i++) {
//            for (int j = 0; (j < N) && (j != i); j++) {
//                System.out.println(i + "-" + j);
//            }
//        }



//        for (int k = 0; k > 0; k++){
//            System.out.println("test");
//        }

//        if (x >= y) {
//            System.out.println("A");
//            if (x >= z) {
//                System.out.println("B");
//            }
//            else {
//                System.out.println("C");
//            }
//        }
//        if ((x < y) && (x < z)) {
//            System.out.println("D");
//        }
//        else {
//            System.out.println("E");
//            if (y >= z) {
//                System.out.println("F");
//            }
//        }

        int[] a = { 1, 6, 5, 3, 0, 2, 4 };
        int n = a.length;
        int[] b = new int[n];
        for (int i = 0; i < n; i++)
            b[a[i]] = i;
        int[] c = new int[n];
        for (int i = 0; i < n; i++)
            c[i] = a[b[i]];

//        for(int j: b){
//            System.out.println(j);
//        }

        for(int j: c) System.out.println(j);


    }

    public static void doSomething(Medium m){
        m.printInfo();
    }

//    public static void doSomething(Vinyl v){
//        v.printInfo();
//    }
}
