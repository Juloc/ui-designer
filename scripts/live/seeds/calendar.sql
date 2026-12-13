-- Made-up rows for the live pages of the stage (scripts/live/capture-all.sh): a normal week in Europe/Berlin, German titles.
-- Not in the calendar repo: its own seed has only English entries. Nothing here is real; the person is the capture's throwaway account.
-- Fits the migrations 001-013 of calendar (entry, routine, area, task, plan_run, plan_change, fixed_source, birthday).
insert into plan_settings (user_id) select id from users limit 1 on conflict do nothing;

with p as (select id from users limit 1),
d as (select (date_trunc('day', now() at time zone 'Europe/Berlin'))::timestamp as today),
rows(day_off, h, m, minutes, title, kind, all_day) as (values
  (0,  7, 30,  30, 'Laufen im Park', 'event', false),
  (0,  9,  0,  60, 'Team-Besprechung', 'appointment', false),
  (0, 12, 30,  45, 'Mittagessen mit Sam', 'event', false),
  (0, 15,  0,  90, 'Zahnarzt', 'appointment', false),
  (0, 19,  0, 120, 'Chorprobe', 'event', false),
  (1,  8,  0,  60, 'Schulweg', 'other', false),
  (1, 10,  0,  30, 'Klempner anrufen', 'appointment', false),
  (1, 18, 30,  90, 'Fußballtraining', 'event', false),
  (2,  0,  0, 1440, 'Freier Tag', 'event', true),
  (2, 11,  0,  60, 'Friseur', 'appointment', false),
  (3,  9, 30,  60, 'Elternabend', 'appointment', false),
  (3, 20,  0,  60, 'Lesekreis', 'event', false),
  (4, 16,  0, 120, 'Geburtstagsfeier Mia', 'event', false),
  (-1, 10, 0,  60, 'Autowerkstatt', 'appointment', false),
  (-2, 14, 0,  60, 'Bank-Termin', 'appointment', false),
  (12, 0,  0, 1440, 'Urlaub beginnt', 'event', true)
)
insert into entry (id, user_id, origin, kind, title, starts_at, ends_at, all_day, zone)
select gen_random_uuid(), p.id, 'hand', r.kind, r.title,
  ((d.today + make_interval(days => r.day_off, hours => r.h, mins => r.m)) at time zone 'Europe/Berlin'),
  ((d.today + make_interval(days => r.day_off, hours => r.h, mins => r.m + r.minutes)) at time zone 'Europe/Berlin'),
  r.all_day, 'Europe/Berlin'
from rows r, p, d;

-- fixed dates: a birthday list with three people and a holiday
insert into fixed_source (id, user_id, kind, title) select '00000000-0000-7000-8000-0000000c0001', id, 'birthdays', 'Geburtstage' from users limit 1;
insert into birthday (id, user_id, name, month, day, year)
select gen_random_uuid(), u.id, b.name, b.m, b.d, b.y
from (select id from users limit 1) u,
     (values ('Mia', extract(month from now() + interval '4 days')::int, extract(day from now() + interval '4 days')::int, 2016),
             ('Oma Erika', extract(month from now() + interval '20 days')::int, extract(day from now() + interval '20 days')::int, 1948),
             ('Sam', extract(month from now() + interval '45 days')::int, extract(day from now() + interval '45 days')::int, null)) b(name, m, d, y);

-- routines and areas and tasks (the plan page)
insert into routine (id, user_id, title, kind, minutes, per_period, times, days_of_week, window_from, window_to, flexible, priority)
select r.id, u.id, r.title, r.kind, r.minutes, r.per, r.times, r.dow, r.wf::time, r.wt::time, r.flex, r.prio
from (select id from users limit 1) u,
     (values ('00000000-0000-7000-8000-0000000c0011'::uuid, 'Lesen', 'routine', 30, 'day', 1, 127, '20:00', '22:00', true, 2),
             ('00000000-0000-7000-8000-0000000c0012'::uuid, 'Sport', 'routine', 45, 'week', 3, 127, '06:30', '08:30', true, 1),
             ('00000000-0000-7000-8000-0000000c0013'::uuid, 'Pause', 'break', 15, 'day', 1, 31, '12:00', '14:00', true, 3)) r(id, title, kind, minutes, per, times, dow, wf, wt, flex, prio);
insert into area (id, user_id, name, hue)
select a.id, u.id, a.name, a.hue from (select id from users limit 1) u,
  (values ('00000000-0000-7000-8000-0000000c0021'::uuid, 'Haushalt', 40), ('00000000-0000-7000-8000-0000000c0022'::uuid, 'Arbeit', 220), ('00000000-0000-7000-8000-0000000c0023'::uuid, 'Familie', 140)) a(id, name, hue);
insert into task (id, user_id, area_id, title, minutes, min_part_minutes, splittable, due_on, priority)
select t.id, u.id, t.area, t.title, t.minutes, t.part, t.split, current_date + t.due, t.prio from (select id from users limit 1) u,
  (values ('00000000-0000-7000-8000-0000000c0031'::uuid, '00000000-0000-7000-8000-0000000c0021'::uuid, 'Steuerunterlagen sortieren', 120, 30, true, 6, 2),
          ('00000000-0000-7000-8000-0000000c0032'::uuid, '00000000-0000-7000-8000-0000000c0022'::uuid, 'Bericht schreiben', 180, 60, true, 3, 1),
          ('00000000-0000-7000-8000-0000000c0033'::uuid, '00000000-0000-7000-8000-0000000c0023'::uuid, 'Geschenk für Mia besorgen', 45, 45, false, 3, 1),
          ('00000000-0000-7000-8000-0000000c0034'::uuid, '00000000-0000-7000-8000-0000000c0021'::uuid, 'Keller aufräumen', 90, 30, true, 14, 3)) t(id, area, title, minutes, part, split, due, prio);

-- one run of the planner and its changes (the pages Änderungen and the run)
insert into plan_run (id, user_id, by, summary, created_at)
select '00000000-0000-7000-8000-0000000c0041', id, 'person', '{"created":3,"moved":1,"removed":0}'::jsonb, now() - interval '2 hours' from users limit 1;
insert into entry (id, user_id, origin, kind, title, starts_at, ends_at, zone, routine_id, plan_key, plan_run_id)
select e.id, u.id, 'routine', e.kind, e.title,
  (date_trunc('day', now() at time zone 'Europe/Berlin') + e.s) at time zone 'Europe/Berlin',
  (date_trunc('day', now() at time zone 'Europe/Berlin') + e.s + make_interval(mins => e.mins)) at time zone 'Europe/Berlin',
  'Europe/Berlin', e.rid, e.key, '00000000-0000-7000-8000-0000000c0041'
from (select id from users limit 1) u,
  (values ('00000000-0000-7000-8000-0000000c0051'::uuid, 'routine', 'Lesen', interval '20 hours', 30, '00000000-0000-7000-8000-0000000c0011'::uuid, 'k-lesen-0'),
          ('00000000-0000-7000-8000-0000000c0052'::uuid, 'break', 'Pause', interval '13 hours', 15, '00000000-0000-7000-8000-0000000c0013'::uuid, 'k-pause-0'),
          ('00000000-0000-7000-8000-0000000c0053'::uuid, 'routine', 'Sport', interval '1 day 6 hours 30 minutes', 45, '00000000-0000-7000-8000-0000000c0012'::uuid, 'k-sport-1')) e(id, kind, title, s, mins, rid, key);
insert into plan_change (run_id, user_id, entry_id, action, before_json, after_json, reason)
select e.plan_run_id, e.user_id, e.id, 'create', null,
  jsonb_build_object('title', e.title, 'start', e.starts_at, 'end', e.ends_at, 'state', 'planned'),
  case e.title when 'Lesen' then 'Freies Fenster am Abend' when 'Pause' then 'Nach dem Termin eine Pause' else 'Zweimal diese Woche, morgens' end
from entry e where e.plan_run_id = '00000000-0000-7000-8000-0000000c0041';
