class Property:
    def __init__(self, address, postalCode, tenure,
                 completionYear, propertyType, area,
                 valuation, commissionRate=0.01):

        if not (isinstance(postalCode, str)
                and len(postalCode) == 6
                and postalCode.isdigit()):
            raise ValueError(
                "postalCode must be a 6-digit string, got: "
                + repr(postalCode))

        self.address = address
        self.postalCode = postalCode
        self.tenure = tenure
        self.completionYear = completionYear
        self.propertyType = propertyType
        self.area = area
        self.commissionRate = commissionRate
        self.valuation = valuation

    def getAddress(self):
        return self.address

    def setAddress(self, address):
        self.address = address

    def getPostalCode(self):
        return self.postalCode

    def setPostalCode(self, postalCode):
        if not (isinstance(postalCode, str)
                and len(postalCode) == 6
                and postalCode.isdigit()):
            raise ValueError(
                "postalCode must be a 6-digit string, got: "
                + repr(postalCode))
        self.postalCode = postalCode

    def getTenure(self):
        return self.tenure

    def setTenure(self, tenure):
        self.tenure = tenure

    def getCompletionYear(self):
        return self.completionYear

    def setCompletionYear(self, completionYear):
        self.completionYear = completionYear

    def getPropertyType(self):
        return self.propertyType

    def setPropertyType(self, propertyType):
        self.propertyType = propertyType

    def getArea(self):
        return self.area

    def setArea(self, area):
        self.area = area

    def getCommissionRate(self):
        return self.commissionRate

    def setCommissionRate(self, commissionRate):
        self.commissionRate = commissionRate

    def getValuation(self):
        return self.valuation

    def setValuation(self, value):
        self.valuation = value


class CommercialProperty(Property):
    def __init__(self, address, postalCode, tenure,
                 completionYear, propertyType, area,
                 valuation, commercialType,
                 commissionRate=0.01):
        super().__init__(
            address, postalCode, tenure,
            completionYear, propertyType, area,
            valuation, commissionRate
        )

        self.commercialType = commercialType

    def getCommercialType(self):
        return self.commercialType

    def setCommercialType(self, type):
        self.commercialType = type


class PropertyAgent:
    def __init__(self, commissionSharingRate=0.7, company="",
                 registrationNumber="", yearStarted=0):

        self.unsoldProperties = []
        self.soldProperties = []
        self.commissionSharingRate = commissionSharingRate
        self.company = company
        self.registrationNumber = registrationNumber
        self.yearStarted = yearStarted

    def addProperty(self, property):
        self.unsoldProperties.append(property)

    def sellProperty(self, property):
        if property in self.unsoldProperties:
            self.unsoldProperties.remove(property)
            self.soldProperties.append(property)

    def getCommission(self):
        total = 0

        for property in self.soldProperties:
            total += (property.valuation *
                      property.commissionRate *
                      self.commissionSharingRate)

        return total


class PropertyAgencyDirector(PropertyAgent):
    MAX_OVERRIDING_RATE = 0.15
    MAX_COMMISSION_SHARING_RATE = 0.90

    def __init__(self, overridingRate=0.05, commissionSharingRate=0.75,
                 company="", registrationNumber="", yearStarted=0):
        super().__init__(
            min(commissionSharingRate, self.MAX_COMMISSION_SHARING_RATE),
            company,
            registrationNumber,
            yearStarted
        )

        self.overridingRate = min(overridingRate, self.MAX_OVERRIDING_RATE)
        self.agents = []

    def getOverridingRate(self):
        return self.overridingRate

    def setOverridingRate(self, rate):
        self.overridingRate = min(rate, self.MAX_OVERRIDING_RATE)

    def getCommissionSharingRate(self):
        return self.commissionSharingRate

    def setCommissionSharingRate(self, rate):
        self.commissionSharingRate = min(
            rate, self.MAX_COMMISSION_SHARING_RATE
        )

    def getAgents(self):
        return self.agents

    def addAgent(self, agent):
        self.agents.append(agent)


class CommissionSlip:
    def __init__(self):
        self.agentCommission = 0.0
        self.overridingCommission = 0.0
        self.directorIncome = 0.0

    def calculateAgentCommission(self, agent):
        self.agentCommission = agent.getCommission()
        return self.agentCommission

    def calculateDirectorCommission(self, director):
        total = 0

        for agent in director.getAgents():
            for property in agent.soldProperties:
                total += (property.valuation *
                          property.commissionRate *
                          agent.commissionSharingRate *
                          director.overridingRate)

        self.overridingCommission = total
        return self.overridingCommission

    def calculateDirectorIncome(self, director):
        # Director's own commission (as an agent) + overriding income
        self.directorIncome = (
            director.getCommission() + self.overridingCommission
        )
        return self.directorIncome

    def displayCommissionSlip(self, agent, director):
        self.calculateAgentCommission(agent)
        self.calculateDirectorCommission(director)
        self.calculateDirectorIncome(director)

        print("=" * 55)
        print("COMMISSION SLIP")
        print("=" * 55)
        print("Agent Company   :", agent.company)
        print("Registration No :", agent.registrationNumber)
        print("Year Started    :", agent.yearStarted)
        print("Sharing Rate    :", agent.commissionSharingRate)
        print("-" * 55)

        print("Sold Properties (per-property commission & share):")
        for property in agent.soldProperties:
            commission = property.valuation * property.commissionRate
            share = commission * agent.commissionSharingRate
            print("  *", property.getAddress(),
                  "|", property.getPropertyType())
            print("      Valuation       :", property.getValuation())
            print("      Commission Rate :", property.getCommissionRate())
            print("      Commission      :", commission)
            print("      Commission Share:", share)

        print("-" * 55)
        print("Agent Total Commission :", self.agentCommission)

        print("-" * 55)
        print("Director Overriding Commission (per Agent):")
        for a in director.getAgents():
            override = 0
            print("  *", a.company, "(", a.registrationNumber, ")")
            for property in a.soldProperties:
                per_property = (property.valuation *
                                property.commissionRate *
                                a.commissionSharingRate *
                                director.overridingRate)
                override += per_property
                print("      -", property.getAddress(),
                      "|", property.getPropertyType(),
                      "| Valuation", property.getValuation(),
                      "| Overriding", per_property)
            print("      Total Overriding:", override)

        print("-" * 55)
        print("Director Overriding Income :", self.overridingCommission)
        print("Director Total Income      :", self.directorIncome)
        print("=" * 55)


# Test the Property System

_property_id = 0


def _next_postal():
    global _property_id
    _property_id += 1
    return f"{600000 + _property_id:06d}"


def _make_property(valuation):
    postal = _next_postal()
    if _property_id % 4 == 0:
        return CommercialProperty(
            "Singapore", postal, "Freehold", 2022, "Commercial",
            2000, valuation, "Office", 0.02
        )
    return Property(
        "Singapore", postal, "Freehold", 2020, "Residential",
        1200, valuation, 0.02
    )


directors = []

for d in range(2):
    director = PropertyAgencyDirector(
        overridingRate=0.05 + d * 0.02,
        company=f"Director Co {d + 1}",
        registrationNumber=f"D{d + 1:03d}",
        yearStarted=2015 + d,
    )

    for a in range(3):
        agent = PropertyAgent(
            commissionSharingRate=0.60 + a * 0.05,
            company=f"Agent Co {d + 1}-{a + 1}",
            registrationNumber=f"D{d + 1}A{a + 1:03d}",
            yearStarted=2018 + a,
        )

        # unsold: at least 5
        for u in range(5):
            agent.addProperty(_make_property(300000 + u * 50000))

        # sold: 3-10
        sold_count = 3 + (d * 3 + a) % 8
        for s in range(sold_count):
            p = _make_property(400000 + s * 60000)
            agent.addProperty(p)
            agent.sellProperty(p)

        director.addAgent(agent)

    directors.append(director)


# Display commission slips and print statistics
slip = CommissionSlip()

print("=" * 55)
print("TEST DATA SUMMARY")
print("=" * 55)
print("Number of Directors:", len(directors))
for d_idx, director in enumerate(directors):
    print(f"  Director {d_idx + 1}: "
          f"overridingRate={director.getOverridingRate()}")
    print(f"    Number of Agents: {len(director.getAgents())}")
    for a_idx, agent in enumerate(director.getAgents()):
        print(f"      Agent {a_idx + 1}: "
              f"unsold={len(agent.unsoldProperties)}, "
              f"sold={len(agent.soldProperties)}")

print()

for director in directors:
    print("\nDIRECTOR COMMISSION SLIP")
    slip.displayCommissionSlip(director, director)

    for agent in director.getAgents():
        print("\nAGENT COMMISSION SLIP")
        slip.displayCommissionSlip(agent, director)
