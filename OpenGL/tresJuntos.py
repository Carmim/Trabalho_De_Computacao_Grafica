import glfw
from OpenGL.GL import *

def init():
    #glClearColor(1,1,1,1)
    glPointSize(10)
    glLineWidth(3)



def render():
    glClear(GL_COLOR_BUFFER_BIT)

    glBegin(GL_POINTS)
    glVertex2f(-0.9,-0.2)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(-0.7,-0.2)
    glVertex2f(-0.4,-0.2)
    glEnd()

    glBegin(GL_TRIANGLES)
    glVertex2f(-0.2,-0.2)
    glVertex2f(0.2,-0.2)
    glVertex2f(0.0,0.2)
    glEnd()

def main():
    glfw.init()
    window = glfw.create_window(800,800,'Trabalho',None,None)
    glfw.make_context_current(window)
    init()
    while not glfw.window_should_close(window):
        render()
        glfw.poll_events()
        glfw.swap_buffers(window)
    glfw.terminate()

if __name__ == '__main__':
    main()