# Lab 7: Fuzz Testing - Airline Baggage Fees
SRN: PES1UG24AM267

## submission note
The complete solution for this lab is located in the **`AM267_Lab7`** folder. 
That folder contains the fixed application module, the updated Hypothesis fuzz tests, and the terminal screenshots of the workflow (from buggy baseline to passing tests).

## about the program
`airline_baggage.py` is a small baggage-handling module with three functions:

*   `parse_booking(code)` - splits a booking string into airline, flight number, and seat letter. 
*   `total_weight(weights_csv)` - takes a comma-separated string of bag weights and calculates the total.
*   `tag_label(name)` - formats a passenger's first initial and last name into a baggage tag string.

## work completed
Fuzz testing was performed using the **Hypothesis** property-based testing library alongside **pytest** to automatically generate edge-case inputs and uncover hidden crashes.

*   **Baseline:** the original application worked for well-formatted inputs but crashed with raw `Traceback` errors when fed malformed data (e.g., missing hyphens, non-numeric weights, or empty strings).
*   **Fuzz testing (uncovering bugs):** implemented property-based tests using `@given(st.text() | st.none())` to feed random Unicode strings and `None` values into all three functions. Hypothesis quickly shrank the failing inputs to their minimal forms (e.g., `''` and `None`), exposing multiple unhandled `ValueError`, `TypeError`, and `IndexError` exceptions.
*   **Defensive programming (fixing bugs):** hardened the application code by adding explicit type checking (`isinstance`), validating string splits, and wrapping type conversions in `try-except` blocks. The `main()` function was also updated so invalid user input prints a clean error message rather than crashing the entire script.
*   **Refining tests:** updated the Hypothesis tests to explicitly catch and allow the newly implemented validation exceptions (`ValueError`, `TypeError`), while still failing on any unexpected crashes.

## final results
*   **Buggy baseline:** `3 failed` (Hypothesis found 2 distinct failures per function, 6 total)
*   **Fixed application:** All bad inputs handled gracefully with clear error messages.
*   **Tests:** `3 passed` successfully.

## directory structure
*   `airline_baggage.py` - The hardened module under test
*   `test_airline_baggage.py` - Hypothesis fuzz tests
*   `SS1_buggy_app_output.png` - Terminal screenshot of the original app crashing on bad input
*   `SS2_failing_tests.png` - Terminal screenshot of pytest failing (Hypothesis finding bugs)
*   `SS3_fixed_app_output.png` - Terminal screenshot of the fixed app handling bad input gracefully
*   `SS4_passing_tests.png` - Terminal screenshot of pytest passing
*   `.gitignore` - Ignores Hypothesis cache directories and Python bytecode

## fuzz testing analysis & report

**Command:** `pytest test_airline_baggage.py -v`

**Baseline (SS2):** The initial fuzz run immediately failed all 3 tests. Because the original functions assumed perfectly formatted inputs, Hypothesis easily found crashing inputs. For example:
*   `parse_booking('')` caused a `ValueError` (not enough values to unpack).
*   `total_weight(None)` caused a `TypeError` (NoneType has no attribute 'split').
*   `tag_label('a')` caused an `IndexError` (list index out of range).

**Analysis:** The gaps were not random; they were fundamental assumptions about input types and formats. Manual testing often misses these because developers test with valid data. Hypothesis automatically probed the boundaries by generating empty strings, `None`, and strings lacking expected delimiters, exposing the fragility of the code.

**Fixes applied:** 
1.  Added `isinstance(s, str)` guards at the start of every function.
2.  Checked the length of split lists before accessing indices (e.g., `if len(parts) != 3: raise ValueError`).
3.  Wrapped `int()` and `float()` conversions in `try-except` blocks to handle malformed numbers cleanly.
4.  Updated the tests to expect `ValueError` and `TypeError`, distinguishing between *intended validation errors* and *unhandled crashes*.

**Result:** `3 passed`; the application successfully catches and handles all weird edge cases without throwing raw tracebacks. Screenshot: `SS4_passing_tests.png`.