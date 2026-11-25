# EC Section B — Object Oriented Programming (C++) [8] and Discrete Structure [8]

Research notes only, not book text. Compiled 2026-11-25.
Questions below are copied verbatim from the cited sources. I only repaired line breaks and formatting that the scrapers damaged; those repairs are flagged inline.
Where a source gives no answer key, the answer line says **"not in source"** and adds my *suggested* key (unverified by the source).

---

## Syllabus

Official IOE M.Sc. entrance, EC stream, Section B (50 Q × 1 mark, 10 % negative marking). Taken from the 2080/2081 IOE Information Brochure §3.2.5 and the edusanjal mirror:

- **6. Object Oriented Programming Language [8]**: object oriented programming concepts; introduction to C++; operator overloading; encapsulation; polymorphism; inheritance; templates and file handling.
- **7. Discrete Structure [8]**: propositional logic and predicate logic; methods of proof and formal reasoning; binary relations; finite state automata; recurrence relation; graph theory and graph algorithms.

The brief adds these depth expectations: virtual functions, vtables, abstract classes, overriding vs overloading, inheritance types, access specifiers, constructor/destructor order, the diamond problem, virtual base classes, fstream modes; and on the discrete side, equivalence relations, partial orders, closures, DFA/NFA, Euler/Hamilton, planarity, colouring, trees, Dijkstra/Prim/Kruskal, BFS/DFS.

Weight: 8 + 8 = **16 of the 50 Section-B marks**, about 32 % of the stream paper.

---

## Found questions

Type codes: `IOE-MSc-past-memory`, `IOE-official-model`, `coaching-model`, `NEC-licence`, `GATE`, `PSC`, `other`.

> **No IOE-MSc-past-memory or IOE-official-model questions for this block were found anywhere public** (see *Sources consulted*). The closest Nepali material is the NEC licence official model paper (ACtE, Nov 2025), NEC licence 2080 memory-based papers, and a Lok Sewa (PSC) computer paper.

### A. Object Oriented Programming (C++)

#### A1. NEC licence — official model question, Computer Engineering (ACtE), 2025 (no answer key in PDF)
Source: https://nec.gov.np/uploads/Model%20Question%20Registration/1763714765897_Model%20question%20of%20Computer%20Engineering.pdf — Year: 2025 (published Nov 2025, "100*1 = 100") — Type: NEC-licence

**OOP-1** (Q15) Which access specifier is used to make the members of a class accessible only within the same class?
a) public b) private c) protected d) public and protected
Answer: not in source (suggested: b)

**OOP-2** (Q16) What is operator overloading in C++?
a) Defining a new operator. b) Overriding an existing operator. c) Changing the behaviour of an existing operator. d) Changing the behaviour of new operator.
Answer: not in source (suggested: c)

**OOP-3** (Q17) What is the difference between ifstream and ofstream in C++?
a) ifstream is used for input, while ofstream is used for output. b) ofstream is used for input, while ifstream is used for output. c) both are used as input. d) both are used as output
Answer: not in source (suggested: a)

**OOP-4** (Q18) What is a class template in C++?
a) A class that can be used to create objects of different types. b) A function that can be used to create objects of different types. c) A variable that can be used to create objects of different types. d) A character that can be used to create objects of different types.
Answer: not in source (suggested: a)

**OOP-5** (Q70) How is a friend function declared inside a class?
a. By using the keyword friend before the function declaration b. By defining the function inside the class without friend keyword c. By declaring the function as public d. By declaring the function as private
Answer: not in source (suggested: a)

**OOP-6** (Q71) What happens when a derived class overrides a base class method?
a. Base class method is called b. Derived class method replaces base class method c. Both methods run simultaneously d. Program throws an error
Answer: not in source (suggested: b)

**OOP-7** (Q72) How do you declare a virtual function in C++?
a. virtual void func(); b. void virtual func(); c. void func() virtual; d. void func();
Answer: not in source (suggested: a. Note that b also compiles, because `void virtual f();` is legal decl-specifier order. That makes the item ambiguous.)

**OOP-8** (Q73) What happens if an exception is thrown but not caught?
a. Program continues normally b. The exception is ignored c. Program crashes or terminates d. The exception is logged and ignored
Answer: not in source (suggested: c, because `std::terminate` is called)

**OOP-9** (Q95) Which principle of OOD promotes code reusability?
a. Encapsulation b. Inheritance c. Abstraction d. Polymorphism
Answer: not in source (suggested: b)

#### A2. NEC licence — memory-based past questions, BCT, Mangsir 2080
Source: tapendrapandey.com compilation, mirrored on Studocu: https://www.studocu.com/row/document/tribhuvan-vishwavidalaya/bachelors-of-computer-application/nec-past-questions-fuck-you/108205887 (also https://www.studocu.com/row/document/pokhara-university/computer-engineering/bct-past-question-collection-tp-for-nec-license-exam-mangshir-2080/122596041) — Year: 2080 BS (2023) — Type: NEC-licence (memory-based)

**OOP-10** (Set I, Sec A, Q34) Which of the following statements about functions and templates is incorrect? a) Overloaded functions can be redefined b) Templates can be redefined c) Macros are efficient than templates d) All statements are correct
Answer (tapendrapandey): All statements are correct. **The PANA Academy transcription of the same item gives "Ans: b and C"** (https://www.studocu.com/row/document/pokhara-university/computer-engineering/pana-2080-mangsir-all-this-is-past-question-collection-of-license/122493985). The key is disputed and the item is poorly worded.

**OOP-11** (Set I, Q47) What is single-level inheritance? a) A class inherited from multiple base classes b) A class inherited from a base class c) A base class inherited from multiple derived classes d) A class that cannot be inherited
Answer: A class inherited from a base class

**OOP-12** (Set I, Section B, Q2) In C++, what is the output of the following code snippet? a) A b) B c) AB d) no output
```cpp
class A { public: virtual void display() { cout << "A"; } };
class B : public A { public: void display() override { cout << "B"; } };
int main() { A* ptr = new B(); ptr->display(); delete ptr; return 0 ; }
```
Answer: b) B *(Source code is given inline on one line; I split it into lines only.)*

**OOP-13** (Set I, Q18) What is the default access specifier for data members in a C++ class? a) Public b) Protected c) Private d) None
Answer: c) Private

**OOP-14** (Set I, Q19) What concept in object-oriented programming allows objects of different classes to be treated as objects of a common base class? a) Encapsulation b) Inheritance c) Polymorphism d) Abstraction
Answer: c) Polymorphism

**OOP-15** (Set II, Q3) If a derived class has a constructor, which of the following is true? a) Constructor of derived is called first and then that of base class b) Constructor of base class is called first and then that of derived class c) Only the derived class constructor is called d) Only the base class constructor is called
Answer: b)

#### A3. Lok Sewa Aayog (PSC) — Computer paper (AIDET), objective section
Source: https://www.studocu.com/row/document/tribhuvan-university/computer-engineering/lok-sewa-old-questions-computer/111032055 — Year: not stated (OCR scan) — Type: PSC. No key in source; the OCR text is partly garbled.

**OOP-16** (Q7) Ability to take many forms is called (A) Polymorphism (B) Encapsulation (C) Member function (D) Inheritance
Answer: not in source (suggested: A)

**OOP-17** (Q8) A pointer can point to object (A) Derived class, base class (B) Void, derived class (C) Void, NULL (D) Base class, derived class
Answer: not in source. The stem is truncated by OCR (probably "A base-class pointer can point to objects of ___ and ___"). Suggested: D.

**OOP-18** (Q9) For proper display of polymorphism, a method in the base class must be declared (A) Private (B) Virtual (C) Public (D) All of the above
Answer: not in source (suggested: B)

**OOP-19** (Q10) Which of these keywords are access specifiers? (A) Private and public (B) Near and far (C) Opened and closed (D) Table and row
Answer: not in source (suggested: A)

**OOP-20** (Q11) A suitable place to store class declarations is (A) Their own header file (B) Auxiliary .cpp file (C) Main .cpp files, along with function definitions (D) None of the above
Answer: not in source (suggested: A)

#### A4. GATE
**OOP-21** Source: https://gateoverflow.in/1346/gate-cse-2005-question-4 (also https://www.geeksforgeeks.org/questions/which-one-of-the-following-are-essential-features-of/) — Year: 2005 — Type: GATE
Which one of the following are essential features of an object-oriented programming language?
I. Abstraction and encapsulation II. Strictly-typedness III. Type-safe property coupled with sub-type rule IV. Polymorphism in the presence of inheritance
A. I and II only B. I and IV only C. I, II and IV only D. I, III and IV only
Answer: B (GO top answer, matching the official key)

#### A5. NEC-prep MCQ compilation (Studocu "Chapter 3 MCQ (C++ Programming)", mostly Sanfoundry-derived)
Source: https://www.studocu.com/row/document/tribhuvan-university/computer-engineering/chapter-3-mcq-c-programming/124130827 — Year: n.d. — Type: other

**OOP-22** (Q15) Which of the following types of operator overloading is not supported in C++? a) Unary operators. b) Binary operators. c) Ternary operators. d) Both unary and binary operators.
Answer: c) Ternary operators.

**OOP-23** (Q16) What is a pure virtual function in C++? a) A function that cannot be overridden in derived classes. b) A function that must be overridden in derived classes. c) A function with a defined body but no functionality. d) A function that is automatically called when an object is created.
Answer: b)

**OOP-24** (Q22) Which of the following is the correct syntax to declare a class template in C++? a) template class ClassName<T> b) class template ClassName<T> c) template<class T> class ClassName d) template<class T> class ClassName<T>
Answer: c)

**OOP-25** (Q44) What is the default visibility of members in a class if no access specifier is provided in C++? a) public b) private c) protected d) friend
Answer: b) private

**OOP-26** (Q55) Which of the following is the correct syntax for defining a copy constructor in C++? a) ClassName(ClassName& obj); b) ClassName(const ClassName& obj); c) ClassName(ClassName obj); d) void ClassName(ClassName obj);
Answer: b). Note that a) is also a legal copy constructor; c) is ill-formed (infinite recursion).

> Caveat on this compilation: its Q37 (`std::is_array<int>`, `<int[]>`, `<int[10]>`) keys "010". The correct output is **011**. Treat its keys with care.

#### A6. C++ output-prediction drills — GeeksforGeeks C++ quizzes (not exam papers; answers are mine, checked by tracing)
Type: other. These are included because the brief asks for "what is the output" practice and no Nepali source offers more than one such item.

**OOP-27** Source: https://www.geeksforgeeks.org/quizzes/virtual-functions-gq/ (Q2) — Predict output of the following program
```cpp
#include<iostream>
using namespace std;

class Base
{
public:
    virtual void show() { cout<<" In Base \n"; }
};

class Derived: public Base
{
public:
    void show() { cout<<"In Derived \n"; }
};

int main(void)
{
    Base *bp = new Derived;
    bp->show();

    Base &br = *bp;
    br.show();

    return 0;
}
```
A) In Base / In Base  B) In Base / In Derived  C) In Derived / In Derived  D) In Derived / In Base
Answer (traced): C. Dynamic dispatch works through both the pointer and the reference.

**OOP-28** Source: same quiz (Q3)
```cpp
#include<iostream>
using namespace std;

class Base
{
public:
    virtual void show() { cout<<" In Base \n"; }
};

class Derived: public Base
{
public:
    void show() { cout<<"In Derived \n"; }
};

int main(void)
{
    Base *bp, b;
    Derived d;
    bp = &d;
    bp->show();
    bp = &b;
    bp->show();
    return 0;
}
```
A) In Base / In Base  B) In Base / In Derived  C) In Derived / In Derived  D) In Derived / In Base
Answer (traced): D

**OOP-29** Source: same quiz (Q5)
```cpp
#include<iostream>
using namespace std;

class Base
{
public:
    virtual void show() = 0;
};

int main(void)
{
    Base b;
    Base *bp;
    return 0;
}
```
A) There are compiler errors in lines "Base b;" and "Base bp;" B) There is compiler error in line "Base b;" C) There is compiler error in line "Base bp;" D) No compiler Error
Answer (traced): B. You cannot instantiate an abstract class, but a pointer to one is fine.

**OOP-30** Source: same quiz (Q6) — Predict the output of following program.
```cpp
#include<iostream>
using namespace std;
class Base
{
public:
    virtual void show() = 0;
};

class Derived : public Base { };

int main(void)
{
    Derived q;
    return 0;
}
```
A) Compiler Error: there cannot be an empty derived class B) Compiler Error: Derived is abstract C) No compiler Error
Answer (traced): B

**OOP-31** Source: https://www.geeksforgeeks.org/quizzes/inheritance-gq/ (Q1) — (no options shown in scrape)
```cpp
#include<iostream>

using namespace std;
class Base1 {
 public:
     Base1()
     { cout << " Base1's constructor called" << endl;  }
};

class Base2 {
 public:
     Base2()
     { cout << "Base2's constructor called" << endl;  }
};

class Derived: public Base1, public Base2 {
   public:
     Derived()
     {  cout << "Derived's constructor called" << endl;  }
};

int main()
{
   Derived d;
   return 0;
}
```
Answer (traced): Base1's, then Base2's, then Derived's constructor. Base constructors run in **declaration order in the base-specifier list**.

**OOP-32** Source: same quiz (Q2) — Output?
```cpp
#include <iostream>
using namespace std;

class Base1 {
 public:
     ~Base1()  { cout << " Base1's destructor" << endl; }
};

class Base2 {
 public:
     ~Base2()  { cout << " Base2's destructor" << endl; }
};

class Derived: public Base1, public Base2 {
   public:
     ~Derived()  { cout << " Derived's destructor" << endl; }
};

int main()
{
   Derived d;
   return 0;
}
```
A) Base1's / Base2's / Derived's destructor B) Derived's / Base2's / Base1's destructor C) Derived's destructor D) Compiler Dependent
Answer (traced): B. Destructors run in reverse order of construction.

**OOP-33** Source: same quiz (Q3) — Assume that an integer takes 4 bytes and there is no alignment in following classes, predict the output.
```cpp
#include<iostream>
using namespace std;

class base {
    int arr[10];
};

class b1: public base { };

class b2: public base { };

class derived: public b1, public b2 {};

int main(void)
{
  cout << sizeof(derived);
  return 0;
}
```
A) 40 B) 80 C) 0 D) 4
Answer (traced): B. This is the diamond problem: without `virtual` inheritance, derived holds two copies of base.

**OOP-34** Source: same quiz (Q4)
```cpp
#include<iostream>

using namespace std;
class P {
public:
   void print()  { cout <<" Inside P"; }
};

class Q : public P {
public:
   void print() { cout <<" Inside Q"; }
};

class R: public Q { };

int main(void)
{
  R r;
  r.print();
  return 0;
}
```
A) Inside P B) Inside Q C) Compiler Error: Ambiguous call to print()
Answer (traced): B. Name lookup finds the nearest ancestor's `print`.

**OOP-35** Source: same quiz (Q5) — Output?
```cpp
#include<iostream>
using namespace std;

class Base {
private:
     int i, j;
public:
    Base(int _i = 0, int _j = 0): i(_i), j(_j) { }
};
class Derived: public Base {
public:
     void show(){
        cout<<" i = "<<i<<"  j = "<<j;
     }
};
int main(void) {
  Derived d;
  d.show();
  return 0;
}
```
A) i = 0 j = 0 B) Compiler Error: i and j are private in Base C) Compiler Error: Could not call constructor of Base
Answer (traced): B

**OOP-36** Source: https://www.geeksforgeeks.org/quizzes/static-keyword-gq/ (Q1)
```cpp
#include <iostream>
using namespace std;

class Player
{
private:
    int id;
    static int next_id;
public:
    int getID() { return id; }
    Player()  {  id = next_id++; }
};
int Player::next_id = 1;

int main()
{
  Player p1;
  Player p2;
  Player p3;
  cout << p1.getID() << " ";
  cout << p2.getID() << " ";
  cout << p3.getID();
  return 0;
}
```
A) Compiler Error B) 1 2 3 C) 1 1 1 D) 3 3 3 E) 0 0 0
Answer (traced): B

**OOP-37** Source: same quiz (Q3)
```cpp
#include<iostream>
using namespace std;

class Test
{
private:
    static int count;
public:
    Test& fun();
};

int Test::count = 0;

Test& Test::fun()
{
    Test::count++;
    cout << Test::count << " ";
    return *this;
}

int main()
{
    Test t;
    t.fun().fun().fun().fun();
    return 0;
}
```
A) Compiler Error B) 4 4 4 4 C) 1 1 1 1 D) 1 2 3 4
Answer (traced): D

**OOP-38** Source: same quiz (Q6) — Predict the output of following C++ program. (no options in scrape)
```cpp
#include <iostream>
using namespace std;

class Test
{
    static int x;
public:
    Test() { x++; }
    static int getX() {return x;}
};

int Test::x = 0;

int main()
{
    cout << Test::getX() << " ";
    Test t[5];
    cout << Test::getX();
}
```
Answer (traced): `0 5`

**OOP-39** Source: https://www.geeksforgeeks.org/quizzes/constructors-gq/ (Q1) — When a copy constructor may be called?
A) When an object of the class is returned by value. B) When an object of the class is passed (to a function) by value as an argument. C) When an object is constructed based on another object of the same class D) When compiler generates a temporary object. E) All of the above
Answer: E

**OOP-40** Source: same quiz (Q3) — Output of following program?
```cpp
#include <iostream>
using namespace std;

class Point {
    Point() { cout << "Constructor called"; }
};

int main()
{
    Point t1;
    return 0;
}
```
A) Runtime Error B) None of these C) Constructor called D) Compiler Error
Answer (traced): D. The constructor is private because `class` members default to private.

**OOP-41** Source: same quiz (Q6) — What is the output of following program?
```cpp
#include <iostream>
using namespace std;

class Point
{
    int x, y;
public:
   Point(const Point &p) { x = p.x; y = p.y; }
   int getX() { return x; }
   int getY() { return y; }
};

int main()
{
    Point p1;
    Point p2 = p1;
    cout << "x = " << p2.getX() << " y = " << p2.getY();
    return 0;
}
```
A) x = garbage value y = garbage value B) x = 0 y = 0 C) Compiler Error
Answer (traced): C. Declaring any constructor, including a copy constructor, suppresses the implicit default constructor.

**OOP-42** Source: https://www.geeksforgeeks.org/quizzes/operator-overloading-gq/ (Q5) — Predict the output?
```cpp
#include<stdlib.h>
#include<stdio.h>
#include<iostream>

using namespace std;

class Test {
    int x;
public:
    void* operator new(size_t size);
    void operator delete(void*);
    Test(int i) {
        x = i;
        cout << "Constructor called \n";
    }
    ~Test() { cout << "Destructor called \n"; }
};

void* Test::operator new(size_t size)
{
    void *storage = malloc(size);
    cout << "new called \n";
    return storage;
}

void Test::operator delete(void *p )
{
    cout<<"delete called \n";
    free(p);
}

int main()
{
    Test *m = new Test(5);
    delete m;
    return 0;
}
```
A) new called / Constructor called / delete called / Destructor called B) new called / Constructor called / Destructor called / delete called C) Constructor called / new called / Destructor called / delete called D) Constructor called / new called / delete called / Destructor called
Answer (traced): B

**OOP-43** Source: https://www.geeksforgeeks.org/quizzes/templates-gq/ (Q3)
```cpp
#include <iostream>
using namespace std;

template <typename T>
T max(T x, T y)
{
    return (x > y)? x : y;
}
int main()
{
    cout << max(3, 7) << std::endl;
    cout << max(3.0, 7.0) << std::endl;
    cout << max(3, 7.0) << std::endl;
    return 0;
}
```
A) 7 / 7.0 / 7.0 B) Compiler Error in all cout statements as data type is not specified. C) Compiler Error in last cout statement as call to max is ambiguous. D) None of the above
Answer (traced): C. Deduction conflict: T cannot be both `int` and `double`. *(Pedantic note: with `using namespace std` the first two calls can also clash with `std::max`. Exam keys use C.)*

**OOP-44** Source: same quiz (Q5) — What is the output of the following code?
```cpp
#include <iostream>
using namespace std;

template <typename T>
void fun(const T& x) {
    static int count = 0;
    cout << count << " ";
    count++;
}

int main() {
    fun<int>(1);
    fun<int>(2);
    fun<double>(3.5);
}
```
A) 0 1 0 B) 0 0 0 C) 0 1 2 D) Compiler Error
Answer (traced): A. Each template instantiation gets its own static variable.

**OOP-45** Source: https://www.geeksforgeeks.org/quizzes/destructors-gq/ (Q2) — Predict the output of following C++ progran
```cpp
#include <iostream>
using namespace std;
int i;
class A
{
public:
    ~A()
    {
        i = 10;
    }
};
int foo()
{
    i = 3;
    A ob;
    return i;
}
int main()
{
    cout << foo() << endl;
    return 0;
}
```
A) 0 B) 3 C) 10 D) None of the above
Answer (traced): B. The return value is copied before `ob` is destroyed. *(Scrape had tokens spaced out, e.g. `~ A ()`; I normalised the whitespace only.)*

### B. Discrete Structure

#### B1. NEC licence — official model question, ACtE, 2025 (no key)
Source: NEC model PDF (URL as in A1) — Year: 2025 — Type: NEC-licence

**DS-1** (Q31) What are the basic limitations of finite state machine?
a) It cannot remember grammar for a language b) It cannot remember arbitrarily large amount of information c) It cannot remember language generated from a grammar d) In cannot remember state transitions
Answer: not in source (suggested: b)

**DS-2** (Q32) Which of the following Machine is specific for Context free grammar?
a) Finite state automata b) Push down automata c) Linear bounded automata d) Turing Machine
Answer: not in source (suggested: b)

**DS-3** (Q33) Turing machine (TM) is more powerful than FMS (Finite State Machine) because
a) tape movement is confined to one direction b) it has no finite state c) it has the capability to remember arbitrarily long sequences of input symbols d) it has finite state
Answer: not in source (suggested: c)

**DS-4** (Q83) In FSM, the initial state is also called:
a. Final state b. Start state c. Idle state d. Temporary state
Answer: not in source (suggested: b)

**DS-5** (Q98) Which symbol is used for negation in FOPL?
a. $\wedge$ b. $\vee$ c. $\neg$ d. $\rightarrow$
Answer: not in source (suggested: c)

#### B2. NEC licence — memory-based, BCT, Mangsir 2080 (tapendrapandey.com via Studocu, URLs as in A2) — Type: NEC-licence

**DS-6** (Set I, Sec B, Q5) What is the correct order of precedence for logical operators? a) Negation, AND, OR, Implication, Bidirectional b) AND, Negation, OR, Implication, Bidirectional c) OR, AND, NEGATION, Implication, Bidirectional d) Bidirectional, AND, OR, Implication, Negation
Answer: a)

**DS-7** (Set II) Pumping Lemma is used to detect: a) regular language b) non regular language c) CFG d) recursively enumerable language
Answer: b) non regular language

**DS-8** (Set II) Finite state machine has how many tuples? a) 4 b) 5 c) 6 d) 7
Answer (source): c) 6. **Caveat:** a DFA/NFA is a 5-tuple $(Q,\Sigma,\delta,q_0,F)$; Mealy and Moore machines are 6-tuples $(Q,\Sigma,\Delta,\delta,\lambda,q_0)$. The source key assumes a transducer reading.

*(Also remembered in the same papers, but unusable because the options or answer were lost: "Warshall algorithm gives:", "Binary tree of h height has at most ... nodes", "Given the production rules S → aSb | e, R → cRd | e ...", "Number of tuples of turing machine".)*

#### B3. Coaching — PANA Academy NEC licence set (Mangsir 2080 recall), Studocu
Source: https://www.studocu.com/row/document/pokhara-university/computer-engineering/pana-2080-mangsir-all-this-is-past-question-collection-of-license/122493985 — Year: 2080 — Type: coaching-model

**DS-9** (Q52) What technique is used to check if a language is regular? a) Turing test b) Pumping lemma c) Halting problem d) thesis
Answer: B: Pumping lemma (source explains it is used to prove a language is *not* regular)

#### B4. Lok Sewa (PSC) computer paper (Studocu, URL as in A3) — Type: PSC

**DS-10** (Q53) An automation is a \_\_\_ device and a grammar is a \_\_\_ device. (A) Generative, cognitive (B) Generative, acceptor (C) Acceptor, cognitive (D) Cognitive, generative
Answer: not in source (suggested: D)

**DS-11** (Q55) If there exists a language L, for which there exists a TM, T, that accepts every word in L and either rejects or loops for every word that is not in L, is called (A) Recursive (B) Recursively enumerable (C) [OCR-lost] (D) None of the above
Answer: not in source (suggested: B)

#### B5. GATE CSE (verbatim from GATE Overflow / GeeksforGeeks / ExamSIDE)
Type: GATE. Answers follow the GO best answer, the ExamSIDE key, or the official key as noted. Items marked † were scraped without their options.

*Graphs: counting, planarity, colouring*

**DS-12** GATE CSE 2021 Set 1 Q16 — https://gateoverflow.in/357435/gate-cse-2021-set-1-question-16
In an undirected connected planar graph $G$, there are eight vertices and five faces. The number of edges in $G$ is \_\_\_\_. (NAT) Answer: **11** ($v-e+f=2$)

**DS-13** GATE CSE 2015 Set 1 Q54 — https://gateoverflow.in/8364/gate-cse-2015-set-1-question-54
Let G be a connected planar graph with $10$ vertices. If the number of edges on each face is three, then the number of edges in G is \_\_\_\_. (NAT) Answer: **24** ($3f=2e$, $10-e+f=2$)

**DS-14** GATE CSE 2005 — ExamSIDE https://questions.examside.com/past-years/gate/question/consider-a-weighted-complete-graph-g-on-the-vertex-set-left-gate-cse-2006-marks-1-a5ezl9eq2wyuodj9.htm †
Let $G$ be a simple connected planar graph with 13 vertices and 19 edges. Then, the number of faces in the planar embedding of the graph is: Answer: **8**

**DS-15** GATE CSE 1990 — https://questions.examside.com/past-years/gate/question/maximum-number-of-edges-in-a-planar-graph-with-n-vertices-is-gate-cse-1992-marks-2-vm425byzmzsiaqkw.htm
A graph is planar if and only if, A) it does not contain subgraphs homeomorphic to K5 and K3, 3. B) it does not contain subgraphs isomorphic to K5 or K3, 3. C) it does not contain subgraphs isomorphic to K5 and K3, 3. D) it does not contain subgraphs homeomorphic to K5 or K3, 3.
Answer: **D** (Kuratowski)

**DS-16** GATE CSE 2009 Q2 — https://gateoverflow.in/796/gate-cse-2009-question-2
What is the chromatic number of an $n$ vertex simple connected graph which does not contain any odd length cycle? Assume $n > 2$. A) $2$ B) $3$ C) $n-1$ D) $n$
Answer: **A** (the graph is bipartite)

**DS-17** GATE CSE 2016 Set 2 Q03 — https://gateoverflow.in/39553/gate-cse-2016-set-2-question-03
The minimum number of colours that is sufficient to vertex-colour any planar graph is \_\_\_\_. (NAT) Answer: **4**

**DS-18** GATE CSE 2009 Q3 — https://gateoverflow.in/804/gate-cse-2009-question-3
Which one of the following is **TRUE** for any simple connected undirected graph with more than $2$ vertices? A) No two vertices have the same degree. B) At least two vertices have the same degree. C) At least three vertices have the same degree. D) All vertices have the same degree.
Answer: **B** (pigeonhole on degrees $1..n-1$)

**DS-19** GATE CSE 2017 Set 2 — https://questions.examside.com/past-years/gate/question/pg-is-an-undirected-graph-with-n-vertices-and-25-e-gate-cse-discrete-mathematics-webxorh65p0fd5nn
$G$ is an undirected graph with $n$ vertices and 25 edges such that each vertex of $G$ has degree at least 3. Then the maximum possible value of $n$ is \_\_\_\_. Answer: **16** ($3n\le 50$)

**DS-20** GATE CSE 2017 Set 1 — same ExamSIDE page
Let $T$ be a tree with 10 vertices. The sum of the degrees of all the vertices in $T$ is \_\_\_\_. Answer: **18**

**DS-21** GATE CSE 2014 Set 1 — same ExamSIDE page
The maximum number of edges in a bipartite graph on 12 vertices is \_\_\_\_. Answer: **36** ($6\cdot 6$)

**DS-22** GATE CSE 2022 — https://questions.examside.com/past-years/gate/question/pconsider-a-simple-undirected-graph-of-10-vertices-if-the-gate-cse-theory-of-computation-finite-automata-and-regular-language-waedd7grrs5ewpaa
Consider a simple undirected graph of 10 vertices. If the graph is disconnected, then the maximum number of edges it can have is \_\_\_\_. Answer: **36** ($K_9$ plus an isolated vertex; my computation, NAT)

**DS-23** GATE CSE 2004 — ExamSIDE (URL as DS-14) †
What is the maximum number of edges in an acyclic undirected graph with $n$ vertices? Answer: **$n-1$**

**DS-24** GATE CSE 2001 — https://questions.examside.com/past-years/gate/question/how-many-undirected-graphs-not-necessarily-connected-can-be-gate-cse-2001-marks-2-fwjsdo28htko7hn9.htm †
how many undirected graphs (not necessarily connected) can be constructed out of a given $V=\{v_1,v_2,\dots,v_n\}$ of $n$ vertices? Answer: **$2^{n(n-1)/2}$**

*Euler / Hamilton / trees / algorithms*

**DS-25** GATE CSE 2007 Q23 — https://gateoverflow.in/1221/gate-cse-2007-question-23
Which of the following graphs has an Eulerian circuit? A) Any $k$-regular graph where $k$ is an even number. B) A complete graph on $90$ vertices. C) The complement of a cycle on $25$ vertices. D) None of the above
Answer: **C**

**DS-26** GATE CSE 2019 — https://www.geeksforgeeks.org/questions/hamiltonian-cycles/
Let G be an undirected complete graph on n vertices, where n > 2. Then, the number of different Hamiltonian cycles in G is equal to A) n! B) 1 C) (n-1)! D) $\frac{(n-1)!}{2}$
Answer: **D**

**DS-27** GATE CSE 2024 Set 1 — https://www.geeksforgeeks.org/questions/the-number-of-spanning-trees-in-a-complete-graph/
The number of spanning trees in a complete graph of 4 vertices labelled A, B, C and D is A) 8 B) 12 C) 16 D) 20
Answer: **16** (Cayley $n^{n-2}$)

**DS-28** GATE CSE 2006 — ExamSIDE (URL as DS-14) †
Consider a weighted complete graph $G$ on the vertex set $\{v_1,v_2,\dots,v_n\}$ such that the weight of the edge $(v_i,v_j)$ is $2|i-j|$. The weight of a minimum spanning tree of $G$ is
Answer: **$2n-2$** (my computation: the chain of adjacent vertices)

**DS-29** GATE CSE 2012 Q40 — https://gateoverflow.in/1765/gate-cse-2012-question-40 (**figure required**)
Consider the directed graph shown in the figure below. There are multiple shortest paths between vertices $S$ and $T$. Which one will be reported by Dijkstra's shortest path algorithm? Assume that, in any iteration, the shortest path to a vertex $v$ is updated only when a strictly shorter path to $v$ is discovered. 1. SDT 2. SBDT 3. SACDT 4. SACET
Answer: **SACET** (official key D)

*Logic*

**DS-30** GATE CSE 2021 Set 1 Q7 — https://gateoverflow.in/357445/gate-cse-2021-set-1-question-7
Let $p$ and $q$ be two propositions. Consider the following two formulae in propositional logic. $S_1:(\neg p\wedge(p\vee q))\rightarrow q$; $S_2: q\rightarrow(\neg p\wedge(p\vee q))$. Which one of the following choices is correct? 1. Both $S_1$ and $S_2$ are tautologies. 2. $S_1$ is a tautology but $S_2$ is not a tautology 3. $S_1$ is not a tautology but $S_2$ is a tautology 4. Neither $S_1$ nor $S_2$ is a tautology
Answer: **2 (B)** (GO comment "B is the correct answer"; $S_1$ is disjunctive syllogism)

**DS-31** GATE CSE 2005 Q40 — https://gateoverflow.in/1165/gate-cse-2005-question-40
Let $P, Q,$ and $R$ be three atomic propositional assertions. Let $X$ denote $(P\vee Q)\rightarrow R$ and $Y$ denote $(P\rightarrow R)\vee(Q\rightarrow R)$. Which one of the following is a tautology? 1. $X\equiv Y$ 2. $X\rightarrow Y$ 3. $Y\rightarrow X$ 4. $\neg Y\rightarrow X$
Answer: **B ($X\rightarrow Y$)** (official key)

**DS-32** GATE CSE 2020 Q39 — https://gateoverflow.in/333192/gate-cse-2020-question-39
Which one of the following predicate formulae is NOT logically valid? Note that $W$ is a predicate formula without any free occurrence of $x$. 1. $\forall x(p(x)\vee W)\equiv\forall x\,p(x)\vee W$ 2. $\exists x(p(x)\wedge W)\equiv\exists x\,p(x)\wedge W$ 3. $\forall x(p(x)\rightarrow W)\equiv\forall x\,p(x)\rightarrow W$ 4. $\exists x(p(x)\rightarrow W)\equiv\forall x\,p(x)\rightarrow W$
Answer: **C** (correct form: $\forall x(p(x)\to W)\equiv\exists x\,p(x)\to W$)

**DS-33** GATE CSE 2005 — https://www.geeksforgeeks.org/questions/what-is-the-first-order-predicate-calculus-statement-equivalent/
What is the first order predicate calculus statement equivalent to the following? Every teacher is liked by some student
A ∀(x) [teacher (x) → ∃ (y) [student (y) → likes (y, x)]] B ∀ (x) [teacher (x) → ∃ (y) [student (y) ^ likes (y, x)]] C ∃ (y) ∀ (x) [teacher (x) → [student (y) ^ likes (y, x)]] D ∀ (x) [teacher (x) ^ ∃ (y) [student (y) → likes (y, x)]]
Answer: **B**

*Relations and functions*

**DS-34** GATE CSE 1998 Q1.6 — https://gateoverflow.in/1643/gate-cse-1998-question-1-6
Suppose $A$ is a finite set with $n$ elements. The number of elements in the largest equivalence relation of A is 1. $n$ 2. $n^2$ 3. $1$ 4. $n+1$
Answer: **B ($n^2$)**

**DS-35** GATE CSE 2007 Q2 — https://www.geeksforgeeks.org/questions/let-s-be-a-set-of-n-elements-the/
Let S be a set of n elements. The number of ordered pairs in the largest and the smallest equivalence relations on S are: A) n and n B) $n^2$ and n C) $n^2$ and 0 D) n and 1
Answer: **B** *(Scrape flattened the superscripts; I restored them.)*

**DS-36** GATE CSE 2010 — https://www.geeksforgeeks.org/questions/what-is-the-possible-number-of-reflexive-relations-on/
What is the possible number of reflexive relations on a set of 5 elements? A) $2^{25}$ B) $2^{20}$ C) $2^{15}$ D) $2^{10}$
Answer: **$2^{20}$** ($2^{n^2-n}$)

**DS-37** GATE CSE 2004 — https://www.geeksforgeeks.org/questions/consider-the-binary-relation-s-x-y/
Consider the binary relation: `S = {(x, y) | y = x+1 and x, y ∈ {0, 1, 2, ...}}` The reflexive transitive closure of S is A) {(x, y) | y > x ...} B) {(x, y) | y ≥ x and x, y ∈ {0, 1, 2, ... }} C) {(x, y) | y < x ...} D) {(x, y) | y ≤ x ...}
Answer: **B**

**DS-38** GATE CSE 2017 Set 2 Q21 — https://gateoverflow.in/118278/gate-cse-2017-set-2-question-21
Consider the set $X=\{a,b,c,d,e\}$ under partial ordering $R=\{(a,a),(a,b),(a,c),(a,d),(a,e),(b,b),(b,c),(b,e),(c,c),(c,e),(d,d),(d,e),(e,e)\}$. The Hasse diagram of the partial order $(X,R)$ is shown below. The minimum number of ordered pairs that need to be added to $R$ to make $(X,R)$ a lattice is \_\_\_\_.
Answer: **0** (it is already the pentagon lattice $N_5$)

**DS-39** GATE CSE 2015 Set 2 — https://www.geeksforgeeks.org/questions/the-number-of-onto-functions-surjective-functions-from-set/
The number of onto functions (surjective functions) from set X = {1, 2, 3, 4} to set Y = {a, b, c} is \_\_\_\_. A) 36 B) 64 C) 81 D) 72
Answer: **36** ($3^4-3\cdot2^4+3$)

**DS-40** GATE CSE 2012 — https://www.geeksforgeeks.org/questions/how-many-onto-or-surjective-functions-are-there-from/
How many onto (or surjective) functions are there from an n-element (n >= 2) set to a 2-element set? A) $2^n$ … *(options were flattened in the scrape: "2(2n - 2)", "2n - 2", "2n - 1", "2n", meaning $2(2^n-2)$, $2^n-2$, $2^n-1$, $2^n$)*
Answer: **$2^n-2$**

*Recurrence and automata*

**DS-41** GATE CSE 1996 Q37 — https://www.geeksforgeeks.org/questions/the-recurrence-relation-t1-2-tn-3tn4n/
The recurrence relation `T(1) = 2; T(n) = 3T(n/4)+n` has the solution, T(n) equals to A) O(n) B) O(log n) C) O(n^3/4) D) None of the above
Answer: **A** (Master theorem case 3: $n^{\log_4 3}<n$)

**DS-42** GATE CSE 2006 Q34 — https://gateoverflow.in/1291/gate-cse-2006-question-34
Consider the regular language $L=(111+11111)^{*}.$ The minimum number of states in any DFA accepting this languages is: 1. $3$ 2. $5$ 3. $8$ 4. $9$
Answer: **D (9)**

---

## High-yield facts

### C++ rules MCQs exploit
- **Default access**: `class` members are private and `struct` members are public. Default inheritance follows the same rule (`class D : B` is private inheritance). Items OOP-13 and OOP-25 test this, and OOP-40 builds a trap on it.
- **Constructor order**: virtual bases first, then direct bases in *declaration order* (not initializer-list order), then members in declaration order, then the constructor body. Destruction runs in exactly the reverse order (OOP-15, 31, 32).
- **Implicit default constructor** disappears once *any* user constructor exists, including a copy constructor (OOP-41).
- **Copy constructor** signature is `X(const X&)`. It is called on pass-by-value, return-by-value (absent elision), `X b = a;` and `X b(a);`. It is **not** called by `b = a;`, which calls `operator=`. Its parameter must be a reference; by-value would recurse infinitely.
- **Default arguments**: they bind trailing parameters right to left, are given once (usually in the declaration), and are bound statically. A virtual function called through a base pointer uses the *base's* default argument with the *derived* body. This is a classic trap.
- **Static members**: one copy per class. They must be defined outside the class (`int T::x = 0;`); a missing definition gives a linker error. Static member functions have no `this` and may access only static members. Each template instantiation has its own statics (OOP-44).
- **Friend**: declared inside the class with `friend`. A friend is not a member, so it has no `this`. Friendship is not inherited, not transitive and not reciprocal. Friends are needed for `operator<<`/`>>` and for symmetric binary operators with a left operand of another type.
- **Operators that cannot be overloaded**: `::`, `.`, `.*`, `?:`, `sizeof`, `typeid`, and the cast keywords. `=`, `()`, `[]` and `->` must be *member* functions. You cannot create new operators or change precedence, arity or associativity. The compiler supplies `=` (and copy/move) by default, but not `==` (pre-C++20).
- **Virtual functions / vtables**: there is one vtable per polymorphic class and one vptr per object. The call is resolved by the object's dynamic type, through a pointer or reference only. Calling through an object by value uses static binding. Constructors cannot be virtual. Inside a constructor or destructor, virtual calls resolve to the current class.
- **Pure virtual / abstract**: `virtual void f() = 0;` makes a class abstract. You cannot create an object of it, but pointers and references are fine (OOP-29). A derived class stays abstract until it overrides every pure virtual (OOP-30).
- **Virtual destructor**: deleting a derived object through a base pointer with a non-virtual base destructor is undefined behaviour; typically only the base destructor runs. MCQs ask "why make the destructor virtual?" Answer: so the derived destructor runs.
- **Object slicing**: assigning or passing a Derived *by value* to a Base copies only the Base part, and virtual calls then hit Base. Pointers and references do not slice.
- **Overriding vs overloading vs hiding**: overloading is the same scope, different parameters, compile time. The return type alone cannot overload. Overriding is a derived class with the same signature and a virtual base, run time. A derived function with the same name *hides* all base overloads unless you write `using Base::f;`.
- **Diamond problem**: without `virtual` inheritance there are two copies of the grand-base (OOP-33: `sizeof` = 80), and access is ambiguous. With `class B1 : virtual public A`, one shared subobject exists, and the *most-derived* class constructs A.
- **Access under inheritance**: public inheritance keeps public/protected as they are. Protected inheritance turns public and protected into protected. Private inheritance turns both into private. Base private members are never accessible in the derived class (OOP-35).
- **Templates**: compile-time polymorphism. Argument deduction requires an exact type match, so `max(3, 7.0)` is a deduction error (OOP-43). Explicit specialisation uses `template<> class X<char> {...}`; partial specialisation is for class templates only. Default template arguments are allowed: `template<class T, class U=double>`.
- **File handling**: `ifstream` reads (default `ios::in`), `ofstream` writes (default `ios::out | ios::trunc`), and `fstream` does both (needs explicit modes). The mode flags are `ios::in`, `out`, `app` (always seek to end before each write), `ate` (open and seek to end once), `trunc`, and `binary`, combined with `|`. Positioning uses `seekg`/`tellg` (get) and `seekp`/`tellp` (put). Check `eof()`, `fail()` and `is_open()`. Binary I/O uses `read((char*)&obj, sizeof obj)` and `write(...)`.
- **`this`**: a `const` pointer (`X* const`) to the current object. It is absent in static functions. `return *this;` enables chaining (OOP-37).
- **OOP pillars** for definition items: encapsulation (data hiding via access specifiers), abstraction, inheritance (reuse), and polymorphism (compile time via overloading/templates, run time via virtual functions).

### Logic
- Precedence: $\neg$ > $\wedge$ > $\vee$ > $\rightarrow$ > $\leftrightarrow$ (DS-6).
- $p\rightarrow q\equiv\neg p\vee q\equiv\neg q\rightarrow\neg p$ (contrapositive). The converse $q\to p$ and the inverse $\neg p\to\neg q$ are equivalent to each other but not to the original.
- $(P\vee Q)\to R\equiv(P\to R)\wedge(Q\to R)$; $P\to(Q\wedge R)\equiv(P\to Q)\wedge(P\to R)$; $(P\wedge Q)\to R\equiv P\to(Q\to R)$ (exportation).
- De Morgan for quantifiers: $\neg\forall x\,P\equiv\exists x\,\neg P$ and $\neg\exists x\,P\equiv\forall x\,\neg P$. $\forall$ distributes over $\wedge$ and $\exists$ over $\vee$, but not the other way round. With $x$ not free in $W$: $\forall x(p\to W)\equiv\exists x\,p\to W$ and $\exists x(p\to W)\equiv\forall x\,p\to W$ (DS-32).
- Translation pattern: "All A are B" is $\forall x(A\to B)$; "Some A are B" is $\exists x(A\wedge B)$ (DS-33).
- Rules of inference: modus ponens, modus tollens, hypothetical syllogism, disjunctive syllogism, addition, simplification, and resolution ($p\vee q,\neg p\vee r\vdash q\vee r$).
- Proof methods: direct, contrapositive, contradiction, cases, and mathematical / strong induction.

### Counting relations and functions ($|A|=n$, $|B|=m$)
| Object | Count |
|---|---|
| Relations on $A$ | $2^{n^2}$ |
| Reflexive (or irreflexive) | $2^{n^2-n}$ |
| Symmetric | $2^{n(n+1)/2}$ |
| Antisymmetric | $2^n\cdot3^{n(n-1)/2}$ |
| Asymmetric | $3^{n(n-1)/2}$ |
| Reflexive and symmetric | $2^{n(n-1)/2}$ |
| Equivalence relations | Bell number $B_n$ (1, 2, 5, 15, 52, …) |
| Functions $A\to B$ | $m^n$ |
| One-one ($n\le m$) | $m!/(m-n)!$ |
| Onto | $\sum_{k=0}^{m}(-1)^k\binom{m}{k}(m-k)^n$; onto a 2-set gives $2^n-2$ |
| Bijections ($n=m$) | $n!$ |
| Largest / smallest equivalence relation | $n^2$ / $n$ pairs |

Other relation facts: a partial order is reflexive, antisymmetric and transitive. A lattice is a poset where every pair has a lub and a glb. The reflexive closure is $R\cup\Delta$, the symmetric closure is $R\cup R^{-1}$, and the transitive closure is $R^+=\bigcup R^i$ (Warshall, $O(n^3)$). Equivalence classes partition the set.

### Recurrences
- Linear homogeneous: characteristic roots $r_i$. Distinct roots give $a_n=\sum c_i r_i^n$; a root of multiplicity $k$ gives $(c_0+c_1n+\dots)r^n$.
- Non-homogeneous with $f(n)=c\,s^n$: try $A s^n$, or $A n^k s^n$ if $s$ is a root of multiplicity $k$.
- Master theorem for $T(n)=aT(n/b)+f(n)$: compare $f$ with $n^{\log_b a}$ (DS-41).
- Classics: Tower of Hanoi $a_n=2a_{n-1}+1\Rightarrow 2^n-1$; Fibonacci; binary search $T(n)=T(n/2)+1\Rightarrow\log n$; merge sort $\Rightarrow n\log n$; derangements $D_n=(n-1)(D_{n-1}+D_{n-2})$.

### Graph formulas
- Handshake lemma: $\sum\deg v=2e$, so the number of odd-degree vertices is even.
- $K_n$ has $\binom n2$ edges and $(n-1)!/2$ Hamiltonian cycles. $K_{m,n}$ has $mn$ edges, and a bipartite graph on $n$ vertices has at most $\lfloor n^2/4\rfloor$ edges. The $n$-cube $Q_n$ has $2^n$ vertices and $n2^{n-1}$ edges.
- Simple graphs on $n$ labelled vertices: $2^{\binom n2}$. A disconnected graph has at most $\binom{n-1}{2}$ edges.
- Trees: $e=n-1$, any two vertices are joined by a unique path, and there are $\ge2$ leaves. A full $m$-ary tree with $i$ internal vertices has $mi+1$ vertices. A binary tree of height $h$ has at most $2^{h+1}-1$ nodes. Cayley: $K_n$ has $n^{n-2}$ spanning trees. A forest with $k$ components has $n-k$ edges.
- Euler: a connected graph has an Euler circuit iff all degrees are even, and an Euler path iff exactly 0 or 2 vertices have odd degree. Hamilton sufficient conditions: Dirac ($\deg\ge n/2$) and Ore ($\deg u+\deg v\ge n$ for non-adjacent $u,v$).
- Planar: $v-e+f=2$ (connected), and $v-e+f=k+1$ with $k$ components. $e\le3v-6$; $e\le2v-4$ if triangle-free. $\sum\deg(\text{faces})=2e$. $K_5$ and $K_{3,3}$ are non-planar (Kuratowski: no subdivision of either). $K_{3,3}$ has the fewest edges of any non-planar graph (9).
- Colouring: $\chi=1$ iff no edges; $\chi=2$ iff bipartite (no odd cycle). $\chi(K_n)=n$; $\chi(C_n)=2$ if $n$ is even and 3 if odd. Planar graphs have $\chi\le4$. $\chi\le\Delta+1$ (Brooks: $\le\Delta$ unless complete or odd cycle). Vizing: $\chi'\in\{\Delta,\Delta+1\}$. Chromatic polynomial of $K_n$: $k(k-1)\cdots(k-n+1)$; of a tree: $k(k-1)^{n-1}$.
- Algorithms: BFS uses a queue and gives shortest paths in unweighted graphs; DFS uses a stack or recursion. Both run in $O(V+E)$ with adjacency lists. Dijkstra assumes non-negative weights and is greedy: $O(V^2)$ or $O((V+E)\log V)$ with a heap. Prim grows one tree (vertex-based, dense graphs); Kruskal sorts edges and uses union-find, $O(E\log E)$. The MST is unique if all weights are distinct. Cut property and cycle property hold.

### FSA facts
- A DFA is a 5-tuple $(Q,\Sigma,\delta,q_0,F)$ with $\delta:Q\times\Sigma\to Q$. An NFA has $\delta:Q\times\Sigma_\varepsilon\to 2^Q$. NFA and DFA are equally powerful; subset construction can blow up to $2^n$ states.
- Mealy and Moore machines are 6-tuples. In a Moore machine output depends on the state, in a Mealy machine on the state and input. Converting Mealy to Moore can need up to $|Q|\cdot|\Delta|$ states.
- Regular languages are closed under $\cup,\cap$, complement, concatenation, $*$, reversal and homomorphism. The pumping lemma proves **non**-regularity. $\{a^nb^n\}$ is not regular.
- Minimal DFA via Myhill–Nerode / partition refinement. "Strings over $\{0,1\}$ whose binary value is divisible by $k$" needs $k$ states. "Length $\equiv r \pmod k$" needs $k$ states. "Contains substring of length $m$" needs $m+1$ states. A minimal DFA for $L$ and for its complement have the same number of states.
- Chomsky hierarchy: Type 3 regular (FA), Type 2 CFL (PDA), Type 1 CSL (LBA), Type 0 RE (TM).

---

## Patterns & frequency

What the Nepali sources found here (NEC 2025 official model, NEC 2080 recall sets, PANA set, Lok Sewa paper) actually ask about:

| Topic | Hits | Comment |
|---|---|---|
| Virtual function / polymorphism / overriding | 7 (NEC model Q71, Q72; NEC 2080 output item; NEC 2080 Q19; PSC Q7, Q9; PSC Q8) | **Most frequent OOP theme.** The only real "what is the output" item in Nepali exams is the `A* ptr = new B(); ptr->display();` virtual-dispatch question. |
| Access specifiers / default access | 4 (NEC model Q15; NEC 2080 Q18; PSC Q10; plus visibility in OOAD Q47) | Easy marks. |
| Inheritance type / ctor order | 3 (NEC 2080 single-level; NEC 2080 base-ctor-first; NEC model Q95 reuse) | |
| Templates | 2 (NEC model Q18; NEC 2080 Q34, disputed key) | |
| Operator overloading | 1 (NEC model Q16) | |
| File streams | 1 (NEC model Q17 ifstream/ofstream) | Mode flags themselves are never asked in Nepali sources but are syllabus. |
| Friend function | 1 (NEC model Q70) | |
| Exceptions | 1 (NEC model Q73) | |
| FSA basics (limitations, start state, tuples, pumping lemma) | 6 (NEC model Q31, Q33, Q83; NEC 2080 tuples, pumping; PANA pumping) | **Most frequent discrete theme in Nepal**, definitional rather than design. |
| Logic (precedence, FOPL symbols) | 2 | |
| Relations / graphs / recurrences | ≈0 in Nepali sources | NEC puts graphs under DSA; IOE EC syllabus explicitly lists them, so lean on GATE-style counting items. |

GATE (which samples B.E.-level discrete maths) concentrates on: **planar/Euler formula** (4 items), **colouring/bipartite** (3), **counting relations/functions** (6), **tautology/FOL equivalence** (4), **Euler/Hamilton** (2), **spanning trees/MST/Dijkstra** (3), **minimal DFA** (1), **Master theorem** (1).

Takeaways for the book:
1. IOE Section B items are 1-mark CBT items, so expect NEC-style definitional MCQs plus short GATE-style one-step numericals: Euler's formula, handshake, $n^{n-2}$, $2^{n^2-n}$, onto counts, and characteristic-root recurrences.
2. The C++ output drills to master are virtual vs non-virtual dispatch through pointer/reference/object, ctor/dtor order (including multiple inheritance), statics, private constructors, abstract instantiation errors, and template deduction.
3. Nepali answer keys (NEC recall, Lok Sewa) are often absent or wrong (the FSM 6-tuple key, the disputed template key). The book should give its own reasoned keys.

---

## Sources consulted

**Useful**
- NEC official model question, Computer Engineering (ACtE), 100 × 1: https://nec.gov.np/uploads/Model%20Question%20Registration/1763714765897_Model%20question%20of%20Computer%20Engineering.pdf (downloaded via curl; read in full)
- NEC licence 2080 Mangsir BCT recall (tapendrapandey.com) on Studocu: https://www.studocu.com/row/document/tribhuvan-vishwavidalaya/bachelors-of-computer-application/nec-past-questions-fuck-you/108205887 and https://www.studocu.com/row/document/pokhara-university/computer-engineering/bct-past-question-collection-tp-for-nec-license-exam-mangshir-2080/122596041
- PANA Academy NEC 2080 set (Studocu preview): https://www.studocu.com/row/document/pokhara-university/computer-engineering/pana-2080-mangsir-all-this-is-past-question-collection-of-license/122493985
- Lok Sewa computer paper (Studocu preview): https://www.studocu.com/row/document/tribhuvan-university/computer-engineering/lok-sewa-old-questions-computer/111032055
- Studocu Chapter 3 C++ MCQ (NEC prep): https://www.studocu.com/row/document/tribhuvan-university/computer-engineering/chapter-3-mcq-c-programming/124130827
- GATE Overflow question pages (listed per item); GeeksforGeeks GATE question pages and C++ quizzes (virtual-functions-gq, inheritance-gq, static-keyword-gq, constructors-gq, operator-overloading-gq, templates-gq, destructors-gq); ExamSIDE GATE graph-theory index https://questions.examside.com/past-years/gate/gate-cse/discrete-mathematics/graph-theory
- Syllabus: https://edusanjal.com/post/tu-ioe-msc-entrance-syllabus-for-electronics-and-computer-engineering/ ; IOE brochure 2081 https://pcampus.edu.np/wp-content/uploads/2025/03/MSC-Brochure-2081.pdf
- Pattern: https://amarnepal.com/topics/postgraduate-entrance-hub-ioe-msc-me-and-mecee-pg ; https://www.ioenotes.edu.np/msc-entrance

**Dead ends / not usable**
- No public IOE M.Sc. EC past or model questions for OOP or Discrete: ioenotes MSc page (info only), ioe.promod.com.np "IOE M.Sc Entrance Model Questions" (link page, PDFs not reachable), ioeagrineer.blogspot (info only), edusanjal/collegenp (syllabus/notices only), scribd brochures (info only), clamphook MSc course (Maths/English only), r/IOENepal threads (requests for notes, no questions), YouTube "Electronics & Computer Engineering Question Set-1 IOE MSc" (Avalon Space; video only, no text).
- Scribd NEC past-question uploads (docs 929951045, 886633013, 936970268, 932343747) show only blurbs; the full text is gated.
- Studocu "NEC Computer Engineering Past Questions (Chapter Wise)" 144795916 and "Chapter 6 MCQ ToC" 124130881 returned no preview text.
- engineeringnepal.com.np computer MCQ bank: 162 questions, but it states they are "reworded, not copied" team-written items and the bank is JS-rendered. Not used as a question source.
- simplequiz.bloggernepal.com NEC model: duplicates the NEC PDF.
- gateoverflow.in is behind a Cloudflare challenge in the headless browser. The web_extract service worked intermittently; several pages (2018 Q28, 2007 Q2, 2002 Q3, 1998 Q1.8, 2024 Q41, 1999 Q2.3, 2021 Q17) failed, so GeeksforGeeks/ExamSIDE mirrors were used instead.
- GATE CS has essentially no C++ output questions (C only), apart from 2005 Q4 on OOP features. The C++ output drills therefore come from GfG quizzes (type `other`).
