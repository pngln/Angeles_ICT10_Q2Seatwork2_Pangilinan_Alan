from pyscript import display, document

def calculate_gwa(e):
    # Get name
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    # Subjects list and units tuple
    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
    units = (1, 1, 1, 1, 1, 1)

    # Gather grades
    grades = [
        float(document.getElementById("science").value),
        float(document.getElementById("math").value),
        float(document.getElementById("english").value),
        float(document.getElementById("filipino").value),
        float(document.getElementById("ict").value),
        float(document.getElementById("pe").value)
    ]

    # Compute GWA
    total_units = sum(units)
    weighted_sum = sum(g * u for g, u in zip(grades, units))
    gwa = weighted_sum / total_units

    # Build output
    result_html = f"""
    <div class='result-box'>
        <h5><b>Name:</b> {fname} {lname}</h5><br>
        <p><b>Science:</b> {grades[0]}</p>
        <p><b>Math:</b> {grades[1]}</p>
        <p><b>English:</b> {grades[2]}</p>
        <p><b>Filipino:</b> {grades[3]}</p>
        <p><b>ICT:</b> {grades[4]}</p>
        <p><b>PE:</b> {grades[5]}</p>

        <h5 class="mt-3" style="color:#8d0000;">
            Your general weighted average is: <b>{gwa:.2f}</b>
        </h5>
    </div>
    """

    document.getElementById("output").innerHTML = result_html
