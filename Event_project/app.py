from flask import Flask, request, redirect, session
app = Flask(__name__)
app.secret_key = "event123"
all_events = []
order_counter = [100]
import json, os
FILE = "orders.json"
if os.path.exists(FILE):
    try:
        data = json.load(open(FILE))
        all_events = data.get("orders", [])
        order_counter = [data.get("counter", 100)]
    except:
        pass

def save_orders():
    json.dump({"orders": all_events, "counter": order_counter[0]}, open(FILE, "w"))

STYLE = "<style> *{font-family:'Segoe UI',Arial,sans-serif;box-sizing:border-box;} body{margin:0;background:#F2F4F7;color:#1A2332;} .navbar{background:#0F2A44;color:white;padding:18px 30px;display:flex;justify-content:space-between;align-items:center;} .navbar b{font-size:22px;} .navbar a{color:#FFC107;text-decoration:none;font-weight:600;font-size:14px;} .container{max-width:850px;margin:30px auto;padding:0 15px;} .card{background:white;padding:30px;border-radius:12px;box-shadow:0 4px 20px rgba(0,0,0,0.08);} h1{margin:0 0 5px 0;font-size:28px;color:#0F2A44;} p.sub{color:#6B7A8F;margin-top:0;} label{font-weight:600;font-size:14px;margin-top:15px;display:block;} input,select{width:100%;padding:12px;margin-top:6px;border:1px solid #D0D7E3;border-radius:8px;font-size:15px;background:#FAFBFC;} input[type=checkbox]{width:20px;height:20px;accent-color:#0F2A44;cursor:pointer;} .btn{width:100%;background:#0F2A44;color:white;border:none;padding:14px;border-radius:8px;font-size:16px;font-weight:700;margin-top:15px;cursor:pointer;display:block;text-align:center;text-decoration:none;} .btn-red{background:#DC3545;color:white;} .btn-green{background:#28A745;color:white;} .result{background:#EAF2FF;border-left:5px solid #0F2A44;padding:20px;border-radius:8px;margin-top:25px;} .task{background:#F8F9FA;padding:10px 12px;border-radius:8px;margin:6px 0;border:1px solid #E9ECEF;} table{width:100%;border-collapse:collapse;margin-top:20px;font-size:14px;} th{background:#0F2A44;color:white;padding:12px;text-align:left;} td{padding:12px;border-bottom:1px solid #E9ECEF;} .stats{display:flex;gap:15px;margin-top:20px;} .stat{flex:1;background:white;padding:20px;border-radius:12px;text-align:center;box-shadow:0 4px 20px rgba(0,0,0,0.08);} .stat h2{margin:0;color:#0F2A44;} .stat p{margin:5px 0 0 0;color:#6B7A8F;font-size:13px;} .badge{padding:5px 10px;border-radius:20px;font-size:12px;font-weight:700;} .pending{background:#FFF3CD;color:#856404;} .confirmed{background:#CCE5FF;color:#004085;} .done{background:#D4EDDA;color:#155724;} .cancelled{background:#F8D7DA;color:#721C24;} .error{background:#FFE0E0;color:#C00;padding:10px;border-radius:8px;margin-top:15px;text-align:center;font-weight:600;} .small-btn{padding:7px 10px;border-radius:6px;text-decoration:none;font-size:12px;font-weight:700;color:white;display:inline-block;margin:2px;} .box{background:#FAFBFC;padding:15px;border-radius:8px;border:1px solid #D0D7E3;margin-top:6px;line-height:35px;} </style>"

HOME = STYLE + """<div class="navbar"><b>EVENT MANAGER</b><a href="/admin">Admin Panel</a></div><div class="container"><div class="card"><h1>Plan Your Event</h1><p class="sub">Event Planning System</p><form method="POST" action="/plan"><label>Apna Naam</label><input name="cname" placeholder="e.g. Sharjeel Iqbal" required><label>Mobile Number</label><input name="phone" placeholder="e.g. 0300-1234567" required><label>Event Type</label><select name="etype"><option>Birthday</option><option>Wedding</option><option>University Event</option><option>Seminar</option><option>Party</option></select><label>Event Name</label><input name="ename" placeholder="e.g. Sharjeel ki Birthday" required><label>Number of Guests</label><input type="number" name="guests" placeholder="e.g. 30 Guests" required><label>Total Budget (Rs)</label><input type="number" name="budget" placeholder="e.g. 50000 Rupees budget" required><label>Event Date</label><input type="date" name="date" required><label>Tasks Select</label><div class="box"><input type="checkbox" name="tasks" value="Venue Booking"> Venue Booking<br><input type="checkbox" name="tasks" value="Food / Catering"> Food / Catering<br><input type="checkbox" name="tasks" value="Decoration"> Decoration<br><input type="checkbox" name="tasks" value="Cake"> Cake<br><input type="checkbox" name="tasks" value="Photography"> Photography<br></div><button class="btn">Order Confirm Karo</button></form></div></div>"""

@app.route('/')
def home():
    return HOME

@app.route('/plan', methods=['POST'])
def plan():
    order_counter[0] = order_counter[0] + 1
    oid = order_counter[0]
    etype = request.form['etype']
    ename = request.form['ename']
    cname = request.form['cname']
    phone = request.form['phone']
    guests = int(request.form['guests'])
    budget = int(request.form['budget'])
    date = request.form['date']
    tasks_list = request.form.getlist('tasks')
    if len(tasks_list) == 0:
        tasks_str = "Not Select Task"
    else:
        tasks_str = ", ".join(tasks_list)
    per_person = budget // max(guests, 1)
    venue = int(budget * 0.35)
    food = int(budget * 0.35)
    decor = int(budget * 0.20)
    other = budget - venue - food - decor
    new_order = {'id': oid, 'cname': cname, 'phone': phone, 'name': ename, 'type': etype, 'guests': guests, 'budget': budget, 'date': date, 'status': 'Pending', 'tasks': tasks_str}
    all_events.append(new_order)
    save_orders()
    html = STYLE + "<div class='navbar'><b>EVENT MANAGER</b><a href='/'>New Event</a></div>"
    html = html + "<div class='container'><div class='card'>"
    html = html + "<h1>Order Ban Gaya!</h1><p>Order ID: <b>#" + str(oid) + "</b> | Status: <span class='badge pending'>Pending</span> | Customer: " + cname + " (" + phone + ")</p>"
    html = html + "<h1 style='font-size:22px;margin-top:20px;'>Event Plan for " + ename + "</h1><p class='sub'>" + etype + " | " + date + " | " + str(guests) + " Guests | Budget Rs. " + str(budget) + "</p>"
    html = html + "<div class='result'><b>Budget Breakdown</b><br><br>Venue: Rs. " + str(venue) + "<br>Food: Rs. " + str(food) + " - Per Person Rs. " + str(per_person) + "<br>Decoration: Rs. " + str(decor) + "<br>Other: Rs. " + str(other) + "</div>"
    html = html + "<h3>Selected Tasks: " + tasks_str + "</h3>"
    html = html + "<a class='btn btn-green' href='/confirm/" + str(oid) + "'>Confirm Order</a>"
    html = html + "<a class='btn btn-red' href='/cancel/" + str(oid) + "'>Cancel Order</a>"
    html = html + "</div></div>"
    return html

@app.route('/confirm/<int:oid>')
def confirm(oid):
    for o in all_events:
        if o['id'] == oid:
            o['status'] = 'Confirmed'
            save_orders()
            html = STYLE + "<div class='navbar'><b>EVENT MANAGER</b><a href='/'>Home</a></div><div class='container'><div class='card'><h1>Order #" + str(oid) + "✨Order Confirm !</h1><p>Shukriya!🎉.</p>"
            "<a class='btn btn-red' href='/cancel/" + str(oid) + "'> Order Cancel </a><a class='btn' href='/'>Order Confirm</a><a class='btn' href='/'>New Event Generate</a></div></div>"
            return html
    return redirect('/')

@app.route('/cancel/<int:oid>')
def cancel(oid):
    for o in all_events:
        if o['id'] == oid:
            if o['status'] == 'Pending' or o['status'] == 'Confirmed':
                o['status'] = 'Cancelled'
                save_orders()
                msg = "Aap ka Order Cancel ho gaya hai."
            else:
                msg = "Ye Order ab Cancel nahi ho sakta. Status: " + o['status']
            html = STYLE + "<div class='navbar'><b>EVENT MANAGER</b><a href='/'>Home</a></div><div class='container'><div class='card'><h1>Order #" + str(oid) + "</h1><p>" + msg + "</p><a class='btn' href='/'>Home Jao</a></div></div>"
            return html
    return redirect('/')

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if not session.get('logged_in'):
        error = ""
        if request.method == 'POST':
            u = request.form.get('username', '').strip()
            p = request.form.get('password', '').strip()
            if u == "admin" and p == "sharjeel@132":
                session['logged_in'] = True
                return redirect('/admin')
            else:
                error = "<div class='error'>Wrong Username ya Password!</div>"
        html = STYLE + "<div class='navbar'><b>EVENT MANAGER</b><a href='/'>Back to Website</a></div><div class='container'><div class='card' style='max-width:450px;margin:40px auto;'><h1 style='text-align:center;'>Admin Login</h1><p class='sub' style='text-align:center;'>Only Admin</p><form method='POST'><label>Username</label><input name='username' placeholder='admin' required><label>Password</label><input type='password' name='password' placeholder='Password' required><button class='btn' type='submit'>Login</button></form>" + error + "</div></div>"
        return html
    total_events = len(all_events)
    total_guests = 0
    total_budget = 0
    for e in all_events:
        if e['status'] != 'Cancelled':
            total_guests = total_guests + e['guests']
            total_budget = total_budget + e['budget']
    rows = ""
    for e in all_events:
        cls = e['status'].lower()
        if e['status'] == 'Pending' or e['status'] == 'Confirmed':
            btns = "<a class='small-btn' style='background:#28A745;' href='/status/" + str(e['id']) + "/Confirm'>Confirm</a> <a class='small-btn' style='background:#DC3545;' href='/status/" + str(e['id']) + "/Cancelled'>Reject</a>"
        else:
            btns = "<span class='badge " + cls + "'>" + e['status'] + "</span>"
        rows = rows + "<tr><td>#" + str(e['id']) + "<br><b>" + e['name'] + "</b><br><small>" + e['cname'] + " - " + e['phone'] + "</small><br><small><b>Tasks:</b> " + e.get('tasks', '-') + "</small></td><td>" + e['type'] + "</td><td>" + str(e['guests']) + "</td><td>Rs. " + str(e['budget']) + "</td><td>" + e['date'] + "</td><td><span class='badge " + cls + "'>" + e['status'] + "</span></td><td>" + btns + "</td></tr>"
    if rows == "":
        rows = "<tr><td colspan='7' style='text-align:center;padding:20px;'>Abhi koi order nahi aaya.</td></tr>"
    html = STYLE + "<div class='navbar'><b>ADMIN PANEL</b><a href='/logout' style='color:white;'>Logout</a></div><div class='container'><div class='stats'><div class='stat'><h2>" + str(total_events) + "</h2><p>Total Orders</p></div><div class='stat'><h2>" + str(total_guests) + "</h2><p>Total Guests</p></div><div class='stat'><h2>Rs. " + str(total_budget) + "</h2><p>Total Budget</p></div></div><div class='card' style='margin-top:20px;'><h1 style='font-size:22px;'>All Orders</h1><table><tr><th>Order / Customer</th><th>Type</th><th>Guests</th><th>Budget</th><th>Date</th><th>Status</th><th>Action</th></tr>" + rows + "</table></div></div>"
    return html

@app.route('/status/<int:oid>/<status>')
def change_status(oid, status):
    if not session.get('logged_in'):
        return redirect('/admin')
    for o in all_events:
        if o['id'] == oid:
            o['status'] = status
            save_orders()
    return redirect('/admin')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)