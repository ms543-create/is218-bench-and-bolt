import re
import sqlite3
import pytest
from app import create_app, can_transition

@pytest.fixture
def setup(tmp_path):
    config={"TESTING":True,"DATABASE":str(tmp_path/'test.sqlite'),"SECRET_KEY":"test-only"}
    return create_app(config).test_client(), config

def token(c, path='/new'):
    return re.search(r'name="csrf_token" value="([^"]+)"',c.get(path).text)[1]

def create(c, **changes):
    data=dict(rider='Demo rider',bike='city',problem='Brake rub',preferred='Friday',csrf_token=token(c))
    data.update(changes)
    return c.post('/new',data=data)

def change(c,target):
    return c.post('/request/1/status',data=dict(target=target,csrf_token=token(c)))

def test_intake_uses_a_separate_session_cookie(setup):
    client, _ = setup
    response = client.get('/new')
    assert any(cookie.startswith('bench_bolt_session=') for cookie in response.headers.getlist('Set-Cookie'))

def test_handoff_restart_and_views(setup):
    c,config=setup
    assert create(c).status_code==303
    for target in ('Accepted','Completed'):
        assert change(c,target).status_code==303
        assert target in c.get('/').text
        assert target in c.get('/request/1').text
    page=create_app(config).test_client().get('/request/1').text
    for text in ('Demo rider','Brake rub','Friday','Completed','Pending review','Accepted','not an appointment'):
        assert text in page
    with sqlite3.connect(config['DATABASE']) as db:
        assert db.execute('SELECT status FROM events ORDER BY id').fetchall()==[('Pending review',),('Accepted',),('Completed',)]

def test_rejected_and_repeated_changes(setup):
    c,config=setup
    create(c)
    assert change(c,'Completed').status_code==409
    assert change(c,'Accepted').status_code==303
    assert change(c,'Accepted').status_code==409
    assert change(c,'Completed').status_code==303
    assert change(c,'Declined').status_code==409
    with sqlite3.connect(config['DATABASE']) as db:
        assert db.execute('SELECT status FROM inquiries').fetchone()[0]=='Completed'
        assert db.execute('SELECT COUNT(*) FROM events').fetchone()[0]==3

@pytest.mark.parametrize('changes',[{'problem':'   '},{'bike':'electric'},{'problem':'x'*241},{'rider':'x'*61},{'preferred':'x'*41}])
def test_invalid_intake(setup,changes):
    c,config=setup
    assert create(c,**changes).status_code==422
    with sqlite3.connect(config['DATABASE']) as db:
        assert db.execute('SELECT COUNT(*) FROM inquiries').fetchone()[0]==0

def test_csrf_local_boundary_and_escape(setup):
    c,_=setup
    assert c.post('/new',data={}).status_code==400
    assert c.get('/',environ_overrides={'REMOTE_ADDR':'203.0.113.1'}).status_code==403
    assert c.get('/',headers={'Host':'attacker.example'}).status_code==403
    create(c,problem='<script>alert(1)</script>')
    assert '&lt;script&gt;' in c.get('/request/1').text
    assert change(c,'Declined').status_code==303
    assert change(c,'Accepted').status_code==409
    assert c.get('/request/999').status_code==404

def test_pattern_comparison():
    def simple(current,target):
        if current=='Pending review': return target in ('Accepted','Declined')
        if current=='Accepted': return target=='Completed'
        return False
    states=('Pending review','Accepted','Declined','Completed','unknown')
    assert all(can_transition(a,b)==simple(a,b) for a in states for b in states)
