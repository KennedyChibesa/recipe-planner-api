from services.MealPlanServices import MealPlanServices
from datetime import datetime 
from extensions import db
from models.Subscription import Subscription

class SubscriptionServices :
    @staticmethod
    def get_subscriber_by_id(id):
        subscriber = Subscription.query.get(id)

        if subscriber is None:
            return None
        
        return  subscriber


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
        
        return subscribers
    
    @staticmethod
    def delete_subscription(id):
        subscription = SubscriptionServices.get_subscriber_by_id(id)

        if subscription is None:
            return False
        
        db.session.delete(subscription)
        db.session.commit()

        return True
    
    @staticmethod
    def subscription_information():
        subscribers = SubscriptionServices.view_all_subscribers()

        total_active = 0
        total_inactive = 0
        total_subscribers = 0

        if not subscribers:
            return {
                "total_subscribers": 0,
                "total_active": 0,
                "total_inactive": 0
            }

        for subscriber in subscribers:
            total_subscribers += 1

            if subscriber.Status == 1:
                total_active += 1
            elif subscriber.Status == 0:
                total_inactive += 1

        return {
            "total_subscribers": total_subscribers,
            "total_active": total_active,
            "total_inactive": total_inactive
        }
