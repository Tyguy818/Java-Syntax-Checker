public class TestFile3 {
    public static void main(String[] args) {
        noBracesDoWhile();
        openBracesDoWhile();
        closedBracesDoWhile();
    }

    public static void noBracesDoWhile() {
        do
            doSomething();
            doSomething();
            doSomething();
        while (condition);
    }

    public static void openBracesDoWhile() {
        do {
            doSomething();
        while (condition);
    }

    public static void closedBracesDoWhile() {
        do
            doSomething();
        } while (condition);
    }
}