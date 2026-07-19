from services.MealPlanServices import MealPlanServices
from datetime import datetime 
from extensions import db
from models.Subscription import Subscription

# status
# Inactive = 0
# Active = 1

class SubscriptionServices :
    @staticmethod
    def get_subscriber_by_id(id):
        subscriber = Subscription.query.get(id)

        if subscriber is None:
            return None
        
        return  subscriber
    
    @staticmethod 
    def deactivate_account (user_id):
        user =SubscriptionServices.get_subscriber_by_id(user_id)

        if not user :
            return False
        
        user.Status = 0 

        db.session.commit()

        return True
    @staticmethod 
    def activate_account (user_id):
        user =SubscriptionServices.get_subscriber_by_id(user_id)

        if not user :
            return False
        
        user.Status = 1

        db.session.commit()

        return True


    @staticmethod 
    def subscribe_to_meal_plan(username,phone_number,meal_plan_id):

        meal_plan = MealPlanServices.get_meal_plan_by_id(meal_plan_id)

        if meal_plan is None:
            return None

        subscription = Subscription(
            UserName = username,
            PhoneNumber = phone_number,
            MealPlanId = meal_plan_id,
            Status = 0 ,
            CreatedAt = datetime.utcnow(),
        )

        db.session.add(subscription)
        db.session.commit()

        return subscription
    
    @staticmethod
    def view_all_subscribers():
        subscribers = Subscription.query.all()
        
        if subscribers is None:
            return None
        
        result = []

        for subscriber in subscribers:
            status = "Inactive"
            if subscriber.Status == 1:
                status = "Active"

            result.append({
                    "id": subscriber.SubscriptionId,
                    "name" : subscriber.UserName,
                    "phone": subscriber.PhoneNumber,
                    "status": status,
                    "planId" : subscriber.MealPlanId,
                    "subscriptionDate": (
                subscriber.CreatedAt.isoformat()
                if subscriber.CreatedAt
                else None
            ),
            })

        return result    
    @staticmethod
    def delete_subscription(id):
        subscription = SubscriptionServices.get_subscriber_by_id(id)

        if subscription is None:
            return False
        
        db.session.delete(subscription)
        db.session.commit()

        return True
    
