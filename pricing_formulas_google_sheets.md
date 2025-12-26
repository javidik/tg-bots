# Pricing Formulas for Google Sheets

This document provides the equivalent formulas for implementing the pricing calculation logic in Google Sheets.

## Constants Setup

First, set up the following constants in your Google Sheets:

| Cell | Name | Value | Description |
|------|------|-------|-------------|
| B1 | S_base | 100 | Base rate per page for Standard tariff |
| B2 | S_sl | 85 | Rate per slide |
| B3 | P_consult_fix | 500 | Fixed consultation fee |
| B4 | S_hour | 600 | Hourly rate for extra work |
| B5 | C_proc | 0.05 | Payment commission (5%) |

## Coefficient Tables

### Tariff Coefficients (K_tar)
| Tariff | Coefficient |
|--------|-------------|
| draft | 0.6 |
| standard | 1.0 |
| premium | 1.8 |

### Subject Complexity Coefficients (K_subj)
| Complexity | Coefficient |
|------------|-------------|
| easy | 1.0 |
| medium | 1.1 |
| hard | 1.25 |

## Input Fields

Assume the following input fields in your sheet:
- B10: Volume (V) - number of pages
- B11: Tariff - dropdown with 'draft', 'standard', 'premium'
- B12: Subject Complexity - dropdown with 'easy', 'medium', 'hard'
- B13: Deadline Days (D) - number of days
- B14: Need Presentation - TRUE/FALSE
- B15: Slides Count (N_sl) - number of slides
- B16: Need Consultation - TRUE/FALSE
- B17: Extra Hours (T) - number of hours

## Formula Implementation

### 1. Base Text Price
```
=B10 * $B$1 * VLOOKUP(B11, TariffCoefficientsTable, 2, FALSE) * VLOOKUP(B12, SubjectCoefficientsTable, 2, FALSE)
```

### 2. Size Coefficient (K_size)
```
=IF(B10<=10, 1.0, IF(B10<=15, 1.1, IF(B10<=20, 1.2, 1.3)))
```

### 3. Rush Coefficient (K_rush)
```
=IF(B13>=7, 1.0, IF(AND(B13>=3, B13<7), 1.3, 1.7))
```

### 4. Presentation Price
```
=IF(B14, B15 * $B$2, 0)
```

### 5. Consultation Price
```
=IF(B16, $B$3, 0)
```

### 6. Extra Work Price
```
=B17 * $B$4
```

### 7. Raw Price
```
=BaseTextPrice * SizeCoefficient * RushCoefficient + PresentationPrice + ConsultationPrice + ExtraWorkPrice
```

### 8. Final Price with Commission
```
=ROUNDUP(RawPrice / (1 - $B$5), 0)
```

## Complete Formula (All-in-One)

For a single comprehensive formula (though it's recommended to use separate cells for clarity):

```
=ROUNDUP(
  (
    (B10 * $B$1 * VLOOKUP(B11, TariffCoefficientsTable, 2, FALSE) * VLOOKUP(B12, SubjectCoefficientsTable, 2, FALSE)) *
    IF(B10<=10, 1.0, IF(B10<=15, 1.1, IF(B10<=20, 1.2, 1.3))) *
    IF(B13>=7, 1.0, IF(AND(B13>=3, B13<7), 1.3, 1.7)) +
    IF(B14, B15 * $B$2, 0) +
    IF(B16, $B$3, 0) +
    B17 * $B$4
  ) / (1 - $B$5),
  0
)
```

## Named Ranges Recommendation

To make the formulas more readable, consider defining these named ranges:
- `BASE_RATE` for $B$1
- `SLIDE_RATE` for $B$2
- `CONSULTATION_FEE` for $B$3
- `HOURLY_RATE` for $B$4
- `COMMISSION_RATE` for $B$5

Then the complete formula becomes:
```
=ROUNDUP(
  (
    (B10 * BASE_RATE * VLOOKUP(B11, TariffCoefficientsTable, 2, FALSE) * VLOOKUP(B12, SubjectCoefficientsTable, 2, FALSE)) *
    IF(B10<=10, 1.0, IF(B10<=15, 1.1, IF(B10<=20, 1.2, 1.3))) *
    IF(B13>=7, 1.0, IF(AND(B13>=3, B13<7), 1.3, 1.7)) +
    IF(B14, B15 * SLIDE_RATE, 0) +
    IF(B16, CONSULTATION_FEE, 0) +
    B17 * HOURLY_RATE
  ) / (1 - COMMISSION_RATE),
  0
)
```