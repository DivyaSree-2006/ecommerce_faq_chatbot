faq_data = {
    "delivery": "Delivery usually takes 3–5 business days depending on your location.",
    "free": "Yes, free shipping is available on orders above ₹999.",
    "slot": "Currently, delivery time slots are not available.",
    "return": "Products can be returned within 7 days of delivery.",
    "refund": "Refunds are processed within 5–7 business days after approval.",
    "exchange": "Yes, exchanges are available for size or damaged products.",
    "payment": "We accept UPI, debit/credit cards, net banking, and Cash on Delivery.",
    "track": "You can track your order from the My Orders section using your order ID.",
    "cancel": "Orders can be cancelled before they are shipped.",
    "size": "Refer to the size guide available on the product page.",
    "care": "Follow the care instructions provided on the product label.",
    "damaged": "Please request a return or replacement within 48 hours of delivery."
}

print("Welcome to the E-Commerce FAQ Chatbot!")
print("Type 'exit' to quit.\n")

while True:
    ques = input("Ask your question: ").lower()

    if ques == "exit":
        print("Thank you for visiting! 😊")
        break

    found = False
    for key in faq_data:
        if key in ques:
            print("\nAnswer:", faq_data[key], "\n")
            found = True
            break

    if not found:
        print("\nAnswer: Sorry, your question is not clear. Please try again.\n")
