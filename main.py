"""CLI interface for the Calculator"""

from calculator import Calculator


def print_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("         CLI CALCULATOR (Stack-Based)")
    print("="*50)
    print("1. Infix Notation        (e.g., 3 + 4 * 2)")
    print("2. Reverse Polish (RPN)  (e.g., 3 4 2 * +)")
    print("3. View History")
    print("4. Clear History")
    print("5. Help")
    print("6. Exit")
    print("="*50)


def print_help():
    """Display help information"""
    print("\n" + "="*50)
    print("HELP - Calculator Information")
    print("="*50)
    print("\n📋 Infix Notation:")
    print("   Standard mathematical notation with operators between operands")
    print("   Example: 5 + 3 * 2")
    print("   Supports: +, -, *, /, //, %, **")
    print("   Parentheses are supported: ( )")
    
    print("\n📋 Reverse Polish Notation (RPN):")
    print("   Postfix notation where operators come after operands")
    print("   Example: 5 3 2 * +  (equals 5 + 3*2 = 11)")
    print("   Supports: +, -, *, /, //, %, **")
    
    print("\n📋 Operators:")
    print("   +   : Addition")
    print("   -   : Subtraction")
    print("   *   : Multiplication")
    print("   /   : Division (float)")
    print("   //  : Integer Division")
    print("   %   : Modulo (remainder)")
    print("   **  : Exponentiation (power)")
    
    print("\n💡 Tips:")
    print("   - Use spaces between tokens in RPN mode")
    print("   - Use spaces between operators/operands in Infix mode")
    print("   - Parentheses work in Infix mode")
    print("="*50)


def format_result(result):
    """Format the result for display"""
    if isinstance(result, float) and result.is_integer():
        return str(int(result))
    return str(result)


def infix_mode(calc):
    """Handle infix notation input and calculation"""
    print("\n📝 Infix Notation Mode")
    print("Enter expression (e.g., 5 + 3 * 2)")
    print("Type 'back' to return to menu\n")
    
    while True:
        try:
            expression = input("Enter expression: ").strip()
            
            if expression.lower() == 'back':
                break
            
            if not expression:
                print("❌ Expression cannot be empty")
                continue
            
            result = calc.evaluate_infix(expression)
            print(f"✅ Result: {format_result(result)}\n")
        
        except ValueError as e:
            print(f"❌ Error: {e}\n")
        except Exception as e:
            print(f"❌ Unexpected error: {e}\n")


def rpn_mode(calc):
    """Handle RPN (Reverse Polish Notation) input and calculation"""
    print("\n📝 RPN Mode (Reverse Polish Notation)")
    print("Enter tokens separated by spaces (e.g., 5 3 2 * +)")
    print("Type 'back' to return to menu\n")
    
    while True:
        try:
            expression = input("Enter expression: ").strip()
            
            if expression.lower() == 'back':
                break
            
            if not expression:
                print("❌ Expression cannot be empty")
                continue
            
            tokens = expression.split()
            result = calc.evaluate_rpn(tokens)
            print(f"✅ Result: {format_result(result)}\n")
        
        except ValueError as e:
            print(f"❌ Error: {e}\n")
        except Exception as e:
            print(f"❌ Unexpected error: {e}\n")


def view_history(calc):
    """Display calculation history"""
    history = calc.get_history()
    
    print("\n" + "="*50)
    print("CALCULATION HISTORY")
    print("="*50)
    
    if not history:
        print("📭 No calculations yet")
    else:
        for i, (tokens, result) in enumerate(history, 1):
            expression = " ".join(tokens)
            print(f"{i}. {expression} = {format_result(result)}")
    
    print("="*50 + "\n")


def main():
    """Main CLI loop"""
    calc = Calculator()
    
    print("\n" + "🎉 "*20)
    print("Welcome to CLI Calculator with Arrays and Stacks!")
    print("🎉 "*20)
    
    while True:
        print_menu()
        choice = input("Select an option (1-6): ").strip()
        
        if choice == '1':
            infix_mode(calc)
        
        elif choice == '2':
            rpn_mode(calc)
        
        elif choice == '3':
            view_history(calc)
        
        elif choice == '4':
            calc.clear_history()
            print("✅ History cleared!\n")
        
        elif choice == '5':
            print_help()
        
        elif choice == '6':
            print("\n👋 Thank you for using CLI Calculator!")
            print("Goodbye!\n")
            break
        
        else:
            print("❌ Invalid option. Please select 1-6.")


if __name__ == "__main__":
    main()
