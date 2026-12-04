import java.util.*;
public class homwork {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
          System.out.println("Enter first number");
        double A = sc.nextDouble();
         System.out.println("Enter second number");
        double B = sc.nextDouble();
         System.out.println("Enter choice");
        int choice = sc.nextInt();
        switch (choice){
            case 1: System.out.println(A + B);     
             break;
            case 2: System.out.println(A - B);
            break;
            case 3: System.out.println(A * B);
            break;
            case 4: System.out.println(A / B);
            break;
            case 5: System.out.println(A % B);
            break;
            default: System.out.println("invalid choice");
                break;
        }

    }
}
