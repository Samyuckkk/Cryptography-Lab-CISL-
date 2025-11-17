import java.security.MessageDigest;
import java.util.Scanner;

public class SHA256Hashing {

    // ------------------ SHA-256 FUNCTION ------------------
    public static String sha256Hash(String message) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");

            // Convert message to bytes and update SHA-256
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
            System.out.println("Error computing SHA-256!");
            return null;
        }
    }

    // ------------------ MAIN PROGRAM ------------------
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a message to hash using SHA-256: ");
        String message = sc.nextLine();

        String hashValue = sha256Hash(message);

        System.out.println("\nOriginal message: " + message);
        System.out.println("SHA-256 hash: " + hashValue);

        sc.close();
    }
}
