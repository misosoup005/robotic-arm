import numpy as np
import matplotlib.pyplot as plt

class Simulation: 

    def __init__(self):
        self.fig = plt.figure(figsize=(10,8)) #creates a canvas of figsize 10x8
        self.ax = self.fig.add_subplot(projection='3d') #creates a 3d plot in the figure

        self.ax.set_xlabel("X (cm)") #label
        self.ax.set_xlim(-15,15) #limits axis between -50 and 50
        self.ax.set_ylabel("Y (cm)")
        self.ax.set_ylim(-15,15)
        self.ax.set_zlabel("Z (cm)")
        self.ax.set_zlim(0,30)
        self.ax.set_box_aspect((1,1,1))

    

    def draw_base(self):
        radius = 6
        height = 4
        delta = np.linspace(0,2*np.pi,50) #50 numbers evenly spaced between 0 and 2 \pi

        #curved surface
        z = np.linspace(0,height,2)
        theta ,z = np.meshgrid(delta,z) 
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        self.ax.plot_surface(x, y, z, color="gray", alpha=0.8)

        #base face
        r = np.linspace(0,radius,2)
        theta_face ,r = np.meshgrid(delta,r)
        x = r * np.cos(theta_face)
        y = r* np.sin(theta_face)

        z_top = np.full_like(x,height)
        z_bottom= np.zeros_like(x)

        self.ax.plot_surface(x,y,z_top,color="gray")
        self.ax.plot_surface(x,y,z_bottom,color="gray")



    def draw_joint(self,center,radius):
        theta = np.linspace(0,2*np.pi,30) #measuring rotation around z axis
        phi = np.linspace(0,np.pi,20) #measuring angle from positive z axis

        theta,phi = np.meshgrid(theta,phi)

        circle_radius = radius*np.sin(phi)

        x = circle_radius*np.cos(theta)
        y = circle_radius*np.sin(theta)
        z = radius*np.cos(phi)

        x = x+ center[0]
        y = y+center[1]
        z = z+ center[2]

        self.ax.plot_surface(x,y,z,color= "blue")

    def draw_link(self,start,end,radius):
        start = np.array(start)
        end = np.array(end)

        direction = end- start

        length = np.linalg.norm(direction)

        if length == 0 :
            return 

        unit_vector = direction/length
         
        
         


    def draw_arm(self):
        pass

    def update(self):
        pass

    def show(self):
        plt.show()




if __name__ == "__main__":
    simulation = Simulation()
    simulation.draw_base()
    simulation.draw_joint((0,0,8),4)
    simulation.draw_joint((0,0,24),3)
    simulation.draw_link((0,0,8),(0,0,24),1.5)
    simulation.show()
