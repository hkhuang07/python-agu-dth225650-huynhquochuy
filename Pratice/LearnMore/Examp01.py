import OrderDrinkSoftWare
selectedOrdered = tree_Ordered.selection()
item_list = []
for itemID in selectedOrdered:
    itm = tree_Ordered.item(itemID,"value")
    nam=itm[1]
    quan=itm[2]
    tol= itm[4]
    item_list.append(nam)
if items:
    totalCost=0
    totalQuantity=0
    for itemID in items:
        item = tree_Order.item(itemID,"value")
        name=item[1]
        cost = int(item[2])
        totalCost += cost
        totalQuantity += 1
        item_list.append(name)

    itemNames = ",".join(item_list)
    orderTime = datetime.datetime.now().strftime("%H:%M:%S")
    tree_Ordered.insert(
                            "","end"
                            values=(orderNumber, itemNames,totalQuantity,orderTime,totalCost)
                        )
    orderNumber += 1

    for itemID in  items:
        tree_Order.delete(itemID)
    txtTotal.delete(0,END)
    
def BillDetail():
    messagebox.showinfo("Message","Select the file which begin with Bill_* ")
    filePath = filedialog.askopenfilename(filetypes=[("Text File","*.txt"),("All Files","*.*")])
    if filePath:
        try:
            with open(filePath,'r') as file:
                #Read content file
                fileContent = file.read()
                #Show content into widget Text
                txtReceipt.delete("1.0", "end")  #Delete Now Content
                txtReceipt.insert("1.0", fileContent)  #Add new content into widget
        except Exception as e:
            print(f"Error opening file: {e}")