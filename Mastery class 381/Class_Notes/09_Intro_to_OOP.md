# Intro to OOP

                - Source PDF: `../Source_PDFs/intro-to-oop-in-python-dec-10-2024.pdf`
                - Extracted text: `../Extracted_PDF_Text/intro-to-oop-in-python-dec-10-2024.md`
                - Suggested topics: Functions and Parameter Passing, Mutation and References, Lambdas and Higher-Order Functions, Decorators, Formatting and Type Conversions, Object-Oriented Programming

                ## Quick Study Notes
                - 1
- OOP in Python - Introduction
- Here is a C++ class implementing rational numbers:
- #include <iostream>
- using namespace std;
- class Rat {
- private:
- int n, d;
- public:
- // Constructors
- Rat() : n(0), d(1) {}
- Rat(int i, int j) : n(i), d(j) {}
- Rat(int i) : n(i), d(1) {}
- // Accessor functions
- int getN() { return n; }
- int getD() { return d; }
- void setN(int i) { n = i; }
- void setD(int i) { d = i; }
- // Arithmetic operators
- Rat operator+(const Rat& r) {
- return Rat(n * r.d + d * r.n, d * r.d);
- }
- Rat operator-(const Rat& r) {
- return Rat(n * r.d - d * r.n, d * r.d);
- }

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
