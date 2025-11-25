public class TestFile5 {
    public static void main(String[] args) {
        noBraces();
        openBraces();
        closedBraces();
    }

    public static void noBraces()
        if (condition)
            doSomething();
            doSomething();
            doSomething();

        while (condition)
            doAnotherThing();

        do
            doSomething();
            doSomething();
        while (condition);

        for (int i = 0; i < 10; i++)
            doSomethingElse();
            doSomething();

        if (anotherCondition)
            doSomething();
        else
            doSomethingElse();

        if (yetAnotherCondition)
            doSomething();
        else if (differentCondition)
            doSomethingDifferent();
        else
            doDefaultThing();

        switch (variable)
            case 1:
                doCase1();
                break;
            case 2:
                doCase2();
                break;
            default:
                doDefault();

    public static void openBraces() {
        if (condition) {
            doSomething();
            doSomething();
            doSomething();

        while (condition) {
            doAnotherThing();

        do {
            doSomething();
            doSomething();
        while (condition);

        for (int i = 0; i < 10; i++) {
            doSomethingElse();
            doSomething();

        if (anotherCondition) {
            doSomething();
        else {
            doSomethingElse();

        if (yetAnotherCondition) {
            doSomething();
        else if (differentCondition) {
            doSomethingDifferent();
        else {
            doDefaultThing();

        switch (variable) {
            case 1:
                doCase1();
                break;
            case 2:
                doCase2();
                break;
            default:
                doDefault();

    public static void closedBraces()
        if (condition)
            doSomething();
            doSomething();
            doSomething();
        }

        while (condition)
            doAnotherThing();
        }

        do
            doSomething();
            doSomething();
        } while (condition);

        for (int i = 0; i < 10; i++)
            doSomethingElse();
            doSomething();
        }

        if (anotherCondition)
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition)
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent();
        } else {
            doDefaultThing();
        }

        switch (variable) {
            case 1:
                doCase1();
                break;
            case 2:
                doCase2();
                break;
            default:
                doDefault();
        }
    }
}