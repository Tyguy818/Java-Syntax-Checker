public class TestFile6 {
    public static void main(String[] args) {
        noBracesTest();
        openBracesTest();
        closedBracesTest();
    }

    public static void noBracesTest() {
        if (condition) 
            doSomething();
            if (nestedCondition) 
                doNestedSomething();
            doSomething();

        while (condition)
            doAnotherThing();
            while (nestedCondition)
                doNestedAnotherThing();

        do 
            doSomething();
            doSomething();
        while (condition);

        for (int i = 0; i < 10; i++)
            doSomethingElse();
            for (int j = 0; j < 5; j++)
                doNestedSomethingElse();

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
    }

    public static void openBracesTest() {
        if (condition) {
            doSomething();
            if (nestedCondition) {
                doNestedSomething();
            doSomething();

        while (condition) {
            doAnotherThing();
            while (nestedCondition) {
                doNestedAnotherThing();

        do {
            doSomething();
            doSomething();
        while (condition);

        for (int i = 0; i < 10; i++) {
            doSomethingElse();
            for (int j = 0; j < 5; j++) {
                doNestedSomethingElse();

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
    }

    public static void closedBracesTest() {
        if (condition)
            doSomething();
            if (nestedCondition)
                doNestedSomething();
            }
            doSomething();
        }

        while (condition)
            doAnotherThing();
            while (nestedCondition)
                doNestedAnotherThing();
            }
        }

        do
            doSomething();
            doSomething();
        } while (condition);

        for (int i = 0; i < 10; i++)
            doSomethingElse();
            for (int j = 0; j < 5; j++)
                doNestedSomethingElse();
            }
        }

        if (anotherCondition)
            doSomething();
        } else
            doSomethingElse();
        }

        if (yetAnotherCondition)
            doSomething();
        } else if (differentCondition)
            doSomethingDifferent();
        } else
            doDefaultThing();
        }
    }
}