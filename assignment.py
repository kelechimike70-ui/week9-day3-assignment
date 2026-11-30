# ============================================================
# QUESTION 1: EXCHANGE TWO WALLET BALANCES
# ============================================================

primaryVaultBalance = 145000
reserveVaultBalance = 82000

# Swap the balances without using a temporary variable
# XOR swapping does not require an extra variable
primaryVaultBalance ^= reserveVaultBalance
reserveVaultBalance ^= primaryVaultBalance
primaryVaultBalance ^= reserveVaultBalance

print("\nQUESTION 1: WALLET BALANCE EXCHANGE")
print("Primary Vault Balance:", primaryVaultBalance)
print("Reserve Vault Balance:", reserveVaultBalance)


# ============================================================
# QUESTION 2: DISPATCH OPERATOR CHECK-IN
# ============================================================

print("\nQUESTION 2: DISPATCH OPERATOR CHECK-IN")

badgeName = input("Enter your full badge name: ")
shiftHours = float(input("Enter your shift hours: "))

# Accept only A, B, or C as the terminal zone
while True:
    zoneInput = input("Enter terminal zone (A, B, or C): ").strip().upper()

    if zoneInput in ("A", "B", "C"):
        terminalZone = zoneInput[0]
        break
    else:
        print("Invalid zone. Please enter A, B, or C.")

hourlyRate = 2500
totalPayout = shiftHours * hourlyRate

print("\n--- DISPATCH SUMMARY ---")
print("Badge Name:", badgeName)
print("Terminal Zone:", terminalZone)
print("Shift Hours:", shiftHours)
print("Hourly Rate: ₦", hourlyRate)
print("Total Payout: ₦", totalPayout)


# ============================================================
# QUESTION 3: COLD STORAGE TEMPERATURE SAFETY
# ============================================================

def evaluateStorageSafety(temperature):
    aboveTwo = temperature > 2
    belowEight = temperature < 8
    atLeastFour = temperature >= 4
    atMostSix = temperature <= 6

    return aboveTwo, belowEight, atLeastFour, atMostSix


currentTempCelsius = 5.4

safetyResults = evaluateStorageSafety(currentTempCelsius)

print("\nQUESTION 3: STORAGE SAFETY")
print("Current Temperature:", currentTempCelsius, "°C")
print("Strictly above 2°C:", safetyResults[0])
print("Strictly below 8°C:", safetyResults[1])
print("At least 4°C:", safetyResults[2])
print("At most 6°C:", safetyResults[3])


# ============================================================
# QUESTION 4: LOAN QUALIFICATION
# ============================================================

def assessLoanQualification(creditScore, minimumCutoff):
    return creditScore >= minimumCutoff


minimumCutoff = 700
applicantScores = [740, 680, 700]

print("\nQUESTION 4: LOAN QUALIFICATION")

for applicantNumber, score in enumerate(applicantScores, start=1):
    qualified = assessLoanQualification(score, minimumCutoff)

    print(
        f"Applicant {applicantNumber} | "
        f"Credit Score: {score} | "
        f"Qualified: {qualified}"
    )


# ============================================================
# QUESTION 5: E-COMMERCE CHECKOUT INVOICE
# ============================================================

def computeNetItemCost(itemBasePrice, voucherDiscount):
    return itemBasePrice - voucherDiscount


itemBasePrice = 28500
voucherDiscount = 4500
deliveryCharge = 1500

# Calculate the discounted item price
discountedPrice = computeNetItemCost(
    itemBasePrice,
    voucherDiscount
)

# Add the delivery charge
totalInvoice = discountedPrice + deliveryCharge

print("\nQUESTION 5: CUSTOMER INVOICE")
print("--------------------------------")
print(f"Original Item Price: ₦{itemBasePrice:,.2f}")
print(f"Voucher Discount:   -₦{voucherDiscount:,.2f}")
print(f"Discounted Price:    ₦{discountedPrice:,.2f}")
print(f"Delivery Charge:    +₦{deliveryCharge:,.2f}")
print("--------------------------------")
print(f"Total Amount Due:    ₦{totalInvoice:,.2f}")


# ============================================================
# QUESTION 6: EVENT ATTENDANCE CHECK
# ============================================================

morningGateIds = [104, 108, 112, 104, 119, 125]
afternoonGateIds = [112, 125, 130, 142, 130]

# Convert lists to sets to remove duplicates
morningSet = set(morningGateIds)
afternoonSet = set(afternoonGateIds)

# Attendees who checked in at both gates
bothGates = morningSet & afternoonSet

# Attendees who appeared only at the morning gate
morningOnly = morningSet - afternoonSet

# All unique attendees across both gates
allAttendees = morningSet | afternoonSet

print("\nQUESTION 6: EVENT ATTENDANCE")
print("Unique Morning Gate IDs:", sorted(morningSet))
print("Unique Afternoon Gate IDs:", sorted(afternoonSet))
print("Attendees at Both Gates:", sorted(bothGates))
print("Morning Gate Only:", sorted(morningOnly))
print("Total Unique Attendees:", len(allAttendees))


# ============================================================
# QUESTION 7: SERVER CLUSTER MANAGEMENT
# ============================================================

serverClusterMap = {
    "lagosNode01": "online",
    "abaNode02": "degraded",
    "abujaNode03": "online",
    "kanoNode04": "offline"
}

# Safely query a server that may not exist
missingNodeStatus = serverClusterMap.get(
    "portHarcourtNode05",
    "Node Not Provisioned"
)

# Update the status of abaNode02
serverClusterMap["abaNode02"] = "online"

# Remove kanoNode04 and capture its previous status
removedNodeStatus = serverClusterMap.pop("kanoNode04", None)

print("\nQUESTION 7: SERVER CLUSTER")
print("Missing Node Status:", missingNodeStatus)
print("Removed Node Last Status:", removedNodeStatus)
print("Updated Cluster State:", serverClusterMap)
print("Active Server Names:", list(serverClusterMap.keys()))


# ============================================================
# QUESTION 8: LEGACY PRODUCT CODE MIGRATION
# ============================================================

legacyProductCode = "NG-ABA-2024"
approvedYears = [2023, 2024, 2025]

print("\nQUESTION 8: PRODUCT CODE MIGRATION")

try:
    # Strings cannot be modified using item assignment
    legacyProductCode[7] = "6"

except TypeError as error:
    print("Modification Error:", error)
    print("Strings are immutable in Python.")

# Update the existing list in place
approvedYears.append(2026)

# Construct the new product code using the latest year
replacementProductCode = "NG-ABA-" + str(approvedYears[-1])

print("Original Product Code:", legacyProductCode)
print("Approved Years:", approvedYears)
print("Replacement Product Code:", replacementProductCode)


# ============================================================
# QUESTION 9: EMPLOYEE DIRECTORY
# ============================================================

employeeNames = ["Chinedu", "Ngozi", "Emeka", "Zainab"]
extensionNumbers = [401, 402, 403, 404]

# Pair employee names with their extensions
employeeDirectory = dict(zip(employeeNames, extensionNumbers))

print("\nQUESTION 9: EMPLOYEE DIRECTORY")
print("Staff members with extensions greater than 402:")

for employee, extension in employeeDirectory.items():
    if extension > 402:
        print(f"Employee: {employee} | Extension: {extension}")


# ============================================================
# QUESTION 10: MARKETING LEAD TRANSFORMATION
# ============================================================

rawLeadBatch = [
    {
        "json": {
            "fullName": "  amaka okafor ",
            "emailAddr": "AMAKA.OKAFOR@EXAMPLE.COM ",
            "spendKobo": 750000,
            "leadScore": 85
        }
    },
    {
        "json": {
            "fullName": "tunde bakare",
            "emailAddr": "tunde@domain.ng",
            "spendKobo": 120000,
            "leadScore": 58
        }
    },
    {
        "json": {
            "fullName": "",
            "emailAddr": "invalid@test.com",
            "spendKobo": 0,
            "leadScore": 20
        }
    }
]


def transformLeadBatch(rawLeadBatch):
    standardizedLeads = []

    for record in rawLeadBatch:

        # Get the data inside the json dictionary
        lead = record["json"]

        # Remove surrounding spaces from the name
        cleanedName = lead["fullName"].strip()

        # Skip records with empty names
        if not cleanedName:
            continue

        # Clean the name and email
        cleanedEmail = lead["emailAddr"].strip().lower()
        cleanedName = cleanedName.title()

        # Convert kobo to naira
        spendNaira = lead["spendKobo"] / 100

        # Assign a priority tier based on the lead score
        leadScore = lead["leadScore"]

        if leadScore >= 80:
            priorityTier = "Hot Lead"

        elif leadScore >= 50:
            priorityTier = "Warm Lead"

        else:
            priorityTier = "Cold Lead"

        # Create the standardized record
        standardizedRecord = {
            "json": {
                "fullName": cleanedName,
                "emailAddr": cleanedEmail,
                "spendNaira": spendNaira,
                "leadScore": leadScore,
                "priorityTier": priorityTier
            }
        }

        standardizedLeads.append(standardizedRecord)

    return standardizedLeads


# Run the transformation pipeline
standardizedLeadBatch = transformLeadBatch(rawLeadBatch)

print("\nQUESTION 10: STANDARDIZED MARKETING LEADS")

for lead in standardizedLeadBatch:
    print(lead)