from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random

angles = {
    "mercury": 0,
    "venus": 0,
    "earth": 0,
    "mars": 0,
    "jupiter": 0,
    "saturn": 0,
    "uranus": 0,
    "neptune": 0,
}

#  نجوم ثابتة
stars = [(random.uniform(-100, 100),
          random.uniform(-100, 100),
          random.uniform(-100, 100)) for _ in range(200)]


def draw_text(x, y, z, text):
    glRasterPos3f(x, y, z)
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))


def draw_stars():
    glColor3f(1, 1, 1)
    glPointSize(2)
    glBegin(GL_POINTS)
    for s in stars:
        glVertex3f(s[0], s[1], s[2])
    glEnd()


def draw_orbit(radius):
    glColor3f(1, 0, 1)
    glBegin(GL_LINE_LOOP)
    for i in range(360):
        theta = 2 * math.pi * i / 360
        x = radius * math.cos(theta)
        z = radius * math.sin(theta)
        glVertex3f(x, 0, z)
    glEnd()


def draw_sphere(radius, color):
    glColor3f(*color)
    quad = gluNewQuadric()
    gluSphere(quad, radius, 50, 50)


def draw_scene():
    global angles

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(0, 30, 80,
              0, 0, 0,
              0, 1, 0)

    draw_stars()

    # ☀️ الشمس
    glPushMatrix()
    glColor3f(1, 1, 0)
    draw_sphere(3, (1, 1, 0))
    glPopMatrix()

    radii = {
        "mercury": 6,
        "venus": 10,
        "earth": 14,
        "mars": 18,
        "jupiter": 25,
        "saturn": 32,
        "uranus": 38,
        "neptune": 45,
    }

    for r in radii.values():
        draw_orbit(r)

    #  عطارد
    glPushMatrix()
    glRotatef(angles["mercury"], 0, 1, 0)
    glTranslatef(radii["mercury"], 0, 0)
    draw_sphere(0.5, (0.7, 0.7, 0.7))
    draw_text(0, 1, 0, "Mercury")
    glPopMatrix()

    #  الزهرة
    glPushMatrix()
    glRotatef(angles["venus"], 0, 1, 0)
    glTranslatef(radii["venus"], 0, 0)
    draw_sphere(0.9, (1, 0.5, 0))
    draw_text(0, 1.2, 0, "Venus")
    glPopMatrix()

    #  الأرض
    glPushMatrix()
    glRotatef(angles["earth"], 0, 1, 0)
    glTranslatef(radii["earth"], 0, 0)
    draw_sphere(1, (1, 1, 1))
    draw_text(0, 1.3, 0, "Earth")
    glPopMatrix()

    #  المريخ
    glPushMatrix()
    glRotatef(angles["mars"], 0, 1, 0)
    glTranslatef(radii["mars"], 0, 0)
    draw_sphere(0.7, (1, 0, 0))
    draw_text(0, 1.1, 0, "Mars")
    glPopMatrix()

    #  المشتري
    glPushMatrix()
    glRotatef(angles["jupiter"], 0, 1, 0)
    glTranslatef(radii["jupiter"], 0, 0)
    draw_sphere(2, (1, 0.8, 0.6))
    draw_text(0, 2.5, 0, "Jupiter")
    glPopMatrix()

    #  زحل + حلقات
    glPushMatrix()
    glRotatef(angles["saturn"], 0, 1, 0)
    glTranslatef(radii["saturn"], 0, 0)

    draw_sphere(1.7, (0.9, 0.8, 0.5))

    # حلقات زحل
    glColor3f(0.8, 0.8, 0.8)
    glBegin(GL_LINE_LOOP)
    for i in range(360):
        theta = 2 * math.pi * i / 360
        x = math.cos(theta) * 2.5
        z = math.sin(theta) * 2.5
        glVertex3f(x, 0, z)
    glEnd()

    draw_text(0, 2.2, 0, "Saturn")
    glPopMatrix()

    #  أورانوس
    glPushMatrix()
    glRotatef(angles["uranus"], 0, 1, 0)
    glTranslatef(radii["uranus"], 0, 0)
    draw_sphere(1.3, (0.5, 1, 1))
    draw_text(0, 1.8, 0, "Uranus")
    glPopMatrix()

    #  نبتون
    glPushMatrix()
    glRotatef(angles["neptune"], 0, 1, 0)
    glTranslatef(radii["neptune"], 0, 0)
    draw_sphere(1.2, (0, 0, 0.7))
    draw_text(0, 1.6, 0, "Neptune")
    glPopMatrix()

    glutSwapBuffers()


def update(value):
    angles["mercury"] += 5
    angles["venus"] += 3
    angles["earth"] += 2
    angles["mars"] += 1
    angles["jupiter"] += 0.5
    angles["saturn"] += 0.3
    angles["uranus"] += 0.2
    angles["neptune"] += 0.1

    glutPostRedisplay()
    glutTimerFunc(33, update, 0)


def init():
    glClearColor(0, 0, 0, 1)
    glEnable(GL_DEPTH_TEST)

    #  Lighting
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)

    glLightfv(GL_LIGHT0, GL_POSITION, [0, 0, 0, 1])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1, 1, 1, 1])

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, 1000/800, 0.1, 200.0)
    glMatrixMode(GL_MODELVIEW)


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(1000, 800)
glutCreateWindow(b"3D Solar System Improved")

init()

glutDisplayFunc(draw_scene)
glutIdleFunc(draw_scene)
glutTimerFunc(33, update, 0)

glutMainLoop()