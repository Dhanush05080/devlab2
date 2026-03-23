#include<stdio.h>
#include<omp.h>
int main(){
int n;
printf("enter the number of iteration:");
scanf("%d",&n);
omp_set_num_threads(2);
printf("\n iteration executed by threads:\n");
for(int i=0;i<n;i++){
int tid=omp_get_thread_num();
printf("thread %d exectes iteration %d \n",tid,i);
}
return 0;
}

