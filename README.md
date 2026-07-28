# Promo-code-and-shipping-fee-validator
A promo code voucher system where certain promo codes can be used to give you a 50% discount or just freeshipping and inputing an even number will give you a 5% discount

# 🛍️ Simple Promo Code Voucher System

## Overview

This is a beginner Python project I built while learning programming through my own practice.

The program simulates a simple online checkout system by calculating a customer's total amount, applying a fixed shipping fee, checking for a promotional voucher, and displaying the final amount to pay.

The goal of this project was to practice working with functions, conditional logic, pattern matching, user input, and simple discount calculations.

---

## Features

* Accepts a customer promo code.
* Accepts the customer's total order amount.
* Automatically adds a fixed shipping fee.
* Applies a promotional discount when a supported voucher code is entered.
* Includes a simple "Lucky Day" shipping discount based on the order amount.
* Displays the final amount after calculations.

---

## Purpose

This project was created as a learning exercise to understand how checkout systems can process user input and apply different pricing rules.

Instead of simply calculating a total, the program demonstrates how multiple conditions—such as promotional vouchers and special discounts—can affect the final amount that a customer pays.

---

## Current Limitations

This is an introductory learning project and has several intentional limitations:

* Does not validate whether the order amount is a valid numeric value.
* Does not repeatedly prompt the user after invalid input.
* Uses a fixed shipping fee.
* Supports only a small set of predefined promo codes.
* Uses simple hardcoded discount rules.
* Does not generate a receipt or save transaction history.

---

## Possible Future Improvements

* Add input validation with user-friendly error messages.
* Continue prompting until valid values are entered.
* Support percentage-based and fixed-amount vouchers.
* Allow multiple promo codes with different discount values.
* Generate an itemized receipt showing discounts and shipping costs.
* Store available promo codes in a file or database.
* Add an expiration date system for vouchers.
* Build a graphical user interface or web version.

---

## Learning Notes

This project is part of my programming learning journey. The objective was to strengthen my understanding of Python functions, conditional logic, arithmetic operations, and the `match` statement by creating a simplified checkout system that applies promotional discounts based on user input.

This project also gave me practice designing programs that follow a real-world workflow: collecting information, processing business rules, and producing a final result.
