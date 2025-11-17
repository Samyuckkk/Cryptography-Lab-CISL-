import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import java.util.Base64;
import java.util.Scanner;

public class AESExample {

    // ------------------ AES ENCRYPT ------------------
    public static String encrypt(String message, SecretKey key) {
        try {
            Cipher cipher = Cipher.getInstance("AES");
            cipher.init(Cipher.ENCRYPT_MODE, key);

            byte[] encryptedBytes = cipher.doFinal(message.getBytes());
            return Base64.getEncoder().encodeToString(encryptedBytes);

        } catch (Exception e) {
            System.out.println("Error while encrypting!");
            return null;
        }
    }

    // ------------------ AES DECRYPT ------------------
    public static String decrypt(String encryptedText, SecretKey key) {
        try {
            Cipher cipher = Cipher.getInstance("AES");
            cipher.init(Cipher.DECRYPT_MODE, key);

            byte[] decodedBytes = Base64.getDecoder().decode(encryptedText);
            byte[] decryptedBytes = cipher.doFinal(decodedBytes);

            return new String(decryptedBytes);

        } catch (Exception e) {
            System.out.println("Error while decrypting!");
            return null;
        }
    }

    // ------------------ MAIN PROGRAM ------------------
    public static void main(String[] args) {

        try {
            Scanner sc = new Scanner(System.in);

            // Generate AES 128-bit key
            KeyGenerator keyGen = KeyGenerator.getInstance("AES");
            keyGen.init(128);  // AES-128
            SecretKey secretKey = keyGen.generateKey();

            System.out.print("Enter a message to encrypt using AES: ");
            String message = sc.nextLine();

            // Encrypt
            String cipherText = encrypt(message, secretKey);

            // Decrypt
            String decryptedText = decrypt(cipherText, secretKey);

            System.out.println("\nOriginal message: " + message);
            System.out.println("Encrypted (AES): " + cipherText);
            System.out.println("Decrypted message: " + decryptedText);

            sc.close();

        } catch (Exception e) {
            System.out.println("Error initializing AES!");
        }
    }
}
