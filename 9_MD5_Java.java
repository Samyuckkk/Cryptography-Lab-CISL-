import java.security.MessageDigest;
import java.util.Scanner;

public class MD5Hashing {

    // ------------------ MD5 FUNCTION ------------------
    public static String md5Hash(String message) {
        try {
            MessageDigest md = MessageDigest.getInstance("MD5");

            // Convert message to bytes and update MD5
            md.update(message.getBytes());

            // Get hashed bytes
            byte[] digest = md.digest();

            // Convert to hex string
            StringBuilder hexString = new StringBuilder();
            for (byte b : digest) {
                String hex = Integer.toHexString(0xff & b);
                if (hex.length() == 1) hexString.append('0');
                hexString.append(hex);
            }

            return hexString.toString();

        } catch (Exception e) {
            System.out.println("Error computing MD5!");
            return null;
        }
    }

    // ------------------ MAIN PROGRAM ------------------
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a message to hash using MD5: ");
        String message = sc.nextLine();

        String hashValue = md5Hash(message);

        System.out.println("\nOriginal message: " + message);
        System.out.println("MD5 hash: " + hashValue);

        sc.close();
    }
}
