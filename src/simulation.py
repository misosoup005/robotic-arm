import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation 

class Simulation: 

    def __init__(self):
        self.fig = plt.figure(figsize=(10,8)) #creates a canvas of figsize 10x8
        self.ax = self.fig.add_subplot(projection='3d') #creates a 3d plot in the figure

        self.upper_arm_length = 16
        self.forearm_length = 12

        self.shoulder_radius = 4
        self.elbow_radius = 3
        self.wrist_radius = 2
        self.link_radius = 1.5
        self.setup_axes()

       

     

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

        unit_vector = direction/length #z-axis direction of cylinder

        reference = np.array([0,0,1])
        if abs(np.dot(unit_vector,reference))>0.99: #checking whether the vectors are almost parallel
            reference = np.array([1,0,0])

        v1 = np.cross(unit_vector,reference) #v1 = unit_vector * reference, x-axis direction of the circle
        v1 = v1/np.linalg.norm(v1) #v1 = v1/|v1| ,

        v2 = np.cross(unit_vector,v1) #v2 = unit_vector* v1, y-axis direction of the circle
    

  
        theta = np.linspace(0,2*np.pi,30)
        t = np.linspace(0,length,2)

        theta,t = np.meshgrid(theta,t)

        x = start[0] + t*unit_vector[0]+ radius * (np.cos(theta) * v1[0] + np.sin(theta)* v2[0])
        y = start[1] + t*unit_vector[1]+ radius * (np.cos(theta) * v1[1] + np.sin(theta) * v2[1])
        z = start[2] + t*unit_vector[2]+ radius * (np.cos(theta) * v1[2] + np.sin(theta) * v2[2])



        self.ax.plot_surface(x,y,z,color="silver")


    def draw_arm(self,yaw,shoulder_angle,elbow_angle):
        shoulder,elbow,wrist = self.forward_kinematics(yaw,shoulder_angle,elbow_angle)
        

        self.draw_base()
        self.draw_link(shoulder,elbow,self.link_radius)
        self.draw_link(elbow,wrist,self.link_radius)
        self.draw_joint(shoulder,self.shoulder_radius)



        self.draw_joint(elbow,self.elbow_radius)
        self.draw_joint(wrist,self.wrist_radius)


    def forward_kinematics(self,yaw,shoulder_angle,elbow_angle):
        yaw = np.radians(yaw)#base rotation , 0deg ->x , 90deg --> y
        shoulder_angle = np.radians(shoulder_angle)
        elbow_angle = np.radians(elbow_angle)

        # calculating elbow position
        #horizontal reach = lcos(theta)
        # vertical reach = lsin(theta)
        shoulder = np.array([0,0,8])
        horizontal = self.upper_arm_length * np.cos(shoulder_angle)
        vertical = self.upper_arm_length * np.sin(shoulder_angle)

        elbow = shoulder + np.array([horizontal * np.cos(yaw),horizontal * np.sin(yaw),vertical])

        forearm_angle = shoulder_angle + elbow_angle -np.pi #measuring interior elbow angle , so we substract pi(180deg)
        horizontal = self.forearm_length * np.cos(forearm_angle)
        vertical = self.forearm_length * np.sin(forearm_angle)


        wrist = elbow + np.array([horizontal * np.cos(yaw),horizontal*np.sin(yaw),vertical])

        return shoulder,elbow,wrist

    def setup_axes(self):
        self.ax.set_xlabel("X (cm)") #label
        self.ax.set_xlim(-30,30) #limits axis between -50 and 50
        self.ax.set_ylabel("Y (cm)")
        self.ax.set_ylim(-30,30)
        self.ax.set_zlabel("Z (cm)")
        self.ax.set_zlim(-20,60)
        self.ax.set_box_aspect((3,3,4))

    def update_from_camera(self,yaw,shoulder_angle,elbow_angle):
        self.ax.clear()
        self.setup_axes()
        self.draw_arm(yaw,shoulder_angle,elbow_angle)
        plt.pause(0.001)

    def update(self,frame):
        self.ax.clear()
        self.setup_axes()


        t = np.radians(frame)
        yaw = frame
        shoulder_angle = 60 + 30 * np.sin(t)
        elbow_angle = 120 + 45 * np.cos(t)

        self.draw_arm(yaw,shoulder_angle,elbow_angle)

    def show(self):
        self.animation = FuncAnimation(self.fig,self.update,frames=360,interval=30,repeat=True)

        plt.show()

        


if __name__ == "__main__":
    simulation = Simulation()


    simulation.show()
