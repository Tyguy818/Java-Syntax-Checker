public class TestFile2 {
    public static void main(String[] args) {
        noBracesSwitch();
        openBracesSwitch();
        closedBracesSwitch();
    }

    public static void noBracesSwitch() {
        // Normal switch without braces
        switch (variable) 
            case 1:
                doCase1();
                doCase1();
                break;
            case 2:
                doCase2();
                doCase2();
                doCase2();
                break;
            default:
                doDefault();
        
        // Rule switch without braces
        switch (variable)
            case 1 -> doCase1();
            case 2 -> doCase2();
            default -> doDefault();
    }

    public static void openBracesSwitch() {
        // Normal switch with only opening brace
        switch (variable) {
            case 1:
                doCase1();
                break;
            case 2:
                doCase2();
                break;
            default:
                doDefault();
        
        // Rule switch with only opening brace
        switch (variable) {
            case 1 -> doCase1();
            case 2 -> doCase2();
            default -> doDefault();
    }

    public static void closedBracesSwitch() {
        // Normal switch with only closing brace
        switch (variable) 
            case 1:
                doCase1();
                break;
            case 2:
                doCase2();
                break;
            default:
                doDefault();
        }
        
        // Rule switch with only closing brace
        switch (variable) 
            case 1 -> doCase1();
            case 2 -> doCase2();
            default -> doDefault();
        }
    }
}