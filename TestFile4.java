public class TestFile4 { 
    public static void main(String[] args) {
        noBracesMethod();
        openBracesMethod();
        closedBracesMethod();
        underIndented();
        overIndented();
        wrongSpacing();
        missingOpenParentheses();
        missingClosedParentheses();
    }

    public static void noBracesMethod()
        if (condition) {
            doSomething();
            doSomething();
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse();
            doSomething(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
            doSomething(); 
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent();
            doSomethingDifferent();
        } else {
            doDefaultThing();
        }

    public static void openBracesMethod() {
        if (condition) {
            doSomething();
            doSomething();
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse();
            doSomethingElse();
            doSomethingElse();
        }

        while (condition) {
            doAnotherThing();
            doAnotherThing();
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent();
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }

    public static void closedBracesMethod()
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }

public static void underIndented() {
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }

        public static void overIndented() {
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }

    publicstatic  voidwrongSpacing() {
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }

    public static void missingOpenParentheses) {
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }

    public static void missingClosedParentheses( {
        if (condition) {
            doSomething(); 
        }

        for (int i = 0; i < 10; i++) {
            doSomethingElse(); 
        }

        while (condition) {
            doAnotherThing(); 
        }

        if (anotherCondition) {
            doSomething();
        } else {
            doSomethingElse();
        }

        if (yetAnotherCondition) {
            doSomething();
        } else if (differentCondition) {
            doSomethingDifferent(); 
        } else {
            doDefaultThing();
        }
    }
}